# /// script
# requires-python = ">=3.11"
# ///
"""List hardcoded literals in Python code that may deserve a name.

Ruff, run through uvx, finds possible secrets and numbers in comparisons. The rest is found here, in
one pass over each file, because Ruff has no rule for it. The code that is read is never changed.
"""

import argparse
import ast
import calendar
import gc
import json
import math
import re
import string
import subprocess
import sys
import warnings
from collections import defaultdict
from functools import cache
from pathlib import Path

RUFF = "ruff@0.17.8"
RUFF_NUMBER = "PLR2004"
# Hardcoded passwords, bind addresses and temp paths.
RISKY = ("S104", "S105", "S106", "S107", "S108")
# Numbers that everybody can read, and text that is too common to mean anything.
PLAIN_NUMBERS = {0, 0.1, 0.5, 1, 24, 60, 100, 1000, 1024}
COMMON_STRINGS = {"", " ", ".", ",", "\n", "\r\n", "\t", "|", '"', "'", "/", "..."}
# A number has a name, or is data, when it stands directly in one of these.
NAMING_PARENTS = (
    ast.Assign, ast.AnnAssign, ast.NamedExpr, ast.FunctionDef, ast.AsyncFunctionDef, ast.arguments,
    ast.List, ast.Dict, ast.Set, ast.Tuple,
)
MAX_PLACES_SHOWN = 6
MAX_FILES_SHOWN = 100
MAX_NAMES_SHOWN = 3
# A report of a hundred thousand lines is no help to anybody.
MAX_NUMBERS_SHOWN = 400
MAX_NUMBER_PLACES_SHOWN = 20
MAX_URLS_SHOWN = 200
MAX_OTHER_FILES_SHOWN = 40
# Enough of a file to tell text from an image or an archive.
SAMPLE_BYTES = 1024
# A shorter piece of text in two files, such as ", ", is no sign of a shared fact.
MIN_SHARED_LETTERS = 3
# These are listed only in a calculation, and whole numbers below them and 10 not at all. Ruff lists
# all of them in comparisons.
SMALL_NUMBERS = range(3, 10)

# A constant whose name has only these words repeats its value, or would fit any value.
NUMBER_WORDS = """zero one two three four five six seven eight nine ten eleven twelve thirteen
    fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy
    eighty ninety hundred thousand million half quarter"""
SIGN_WORDS = """ampersand asterisk backslash colon comma dash dot equals hash hyphen minus newline
    percent period pipe plus quote semicolon slash space star tab underscore"""
VAGUE_WORDS = """amount const constant count default factor limit max maximum min minimum num number
    size string text threshold value"""
WORDS_THAT_EXPLAIN_NOTHING = set(f"{NUMBER_WORDS} {SIGN_WORDS} {VAGUE_WORDS}".split())

# What people type by hand although Python has it, and the fewest decimals that can't be chance.
KNOWN_NUMBERS = {"math.pi": (math.pi, 2), "math.e": (math.e, 3), "math.tau": (math.tau, 3)}
KNOWN_TEXTS = {
    getattr(string, name): f"string.{name}"
    for name in ("ascii_lowercase", "ascii_uppercase", "ascii_letters", "digits", "hexdigits",
                 "punctuation")
}
KNOWN_LISTS = {
    tuple(word.lower() for word in getattr(calendar, name) if word): f"calendar.{name}"
    for name in ("month_name", "month_abbr", "day_name", "day_abbr")
}

# A field with one of these words says which person or record it is.
WHO_WORDS = {"email", "id", "login", "name", "phone", "sku", "username"}
SQL_WHO = re.compile(r"\b\w*(?:id|email|name)\s*(?:=|<>|!=|(?:not\s+)?in\s*\()\s*['\d]", re.IGNORECASE)

SKIPPED_FOLDERS = {".venv", "venv", "node_modules", "migrations", "__pycache__", "build", "dist"}
TEST_FOLDERS = {"tests", "test"}

RUFF_NUMBER_MESSAGE = re.compile(r"replacing `(.+?)` with")
URL = re.compile(r"""https?://[^\s"'`<>)]+""")
# Only after a space or a quote: in `user:password@host` the part before the @ is a secret.
EMAIL = re.compile(r"""(?:^|[\s"'<(,])[\w.+-]+@[\w-]+\.[\w.-]+""")


def python_files(paths, include_tests):
    found = set()
    for path in paths:
        if path.is_file():
            found.add(path)
            continue
        for file in path.rglob("*.py"):
            folders = set(file.relative_to(path).parts[:-1])
            is_test = folders & TEST_FOLDERS or file.name.startswith("test_")
            if folders & SKIPPED_FOLDERS or (is_test and not include_tests):
                continue
            found.add(file)
    return sorted(found)


def other_files(paths):
    """The text files next to the code that no linter here reads: templates, SQL, YAML."""
    found = set()
    for path in paths:
        for file in path.rglob("*") if path.is_dir() else ():
            parts = file.relative_to(path).parts
            hidden = any(part.startswith(".") for part in parts)
            if hidden or SKIPPED_FOLDERS & set(parts) or file.suffix == ".py":
                continue
            if file.is_file() and is_text(file):
                found.add(file)
    return sorted(found)


def is_text(file):
    try:
        with file.open("rb") as opened:
            return b"\0" not in opened.read(SAMPLE_BYTES)
    except OSError:
        return False


def run(command):
    done = subprocess.run(command, check=False, capture_output=True, text=True)
    # Ruff exits 1 when it finds something; anything above that is a failure.
    if done.returncode > 1 or (done.returncode == 1 and not done.stdout):
        sys.exit(f"{' '.join(command[:4])} failed:\n{done.stderr[-2000:]}")
    return done.stdout


def ruff_findings(files):
    command = ["uvx", RUFF, "check", "--isolated", "--no-cache", "--output-format=json"]
    report = run([*command, f"--select={','.join((RUFF_NUMBER, *RISKY))}", "--", *files])
    return [
        {"file": f["filename"], "line": f["location"]["row"], "rule": f["code"] or "syntax",
         "text": f["message"]}
        for f in json.loads(report)
    ]


def parse(sources):
    """The syntax tree of each file, and the files that have none: ({file: tree}, [finding])."""
    trees, broken = {}, []
    for name, source in sources.items():
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                trees[name] = ast.parse("\n".join(source))
        except (SyntaxError, ValueError) as error:
            line = getattr(error, "lineno", None) or 1
            broken.append({"file": name, "line": line, "rule": "syntax", "text": str(error)})
    return trees, broken


@cache
def nodes(tree):
    """Every part of a file. Kept, because several lists below look through all of them."""
    return list(ast.walk(tree))


def constants(tree):
    """Each constant of a file in order: (node, parent, is it in a type or an f-string).

    The context is carried down in one pass. Looking it up from each constant is slow in a long file.
    """
    found, todo = [], [(tree, None, False)]
    while todo:
        node, parent, is_part = todo.pop()
        if isinstance(node, ast.Constant):
            found.append((node, parent, is_part))
            continue
        is_part = is_part or isinstance(node, ast.JoinedStr)
        # A minus sign is part of the number.
        above = parent if isinstance(node, ast.UnaryOp) else node
        for field, value in ast.iter_fields(node):
            is_type = is_part or field in {"annotation", "returns"}
            for child in value if isinstance(value, list) else [value]:
                if isinstance(child, ast.AST):
                    todo.append((child, above, is_type))
    return sorted(found, key=lambda f: (f[0].lineno, f[0].col_offset))


def is_unnamed_number(node, parent):
    if type(node.value) not in {int, float} or node.value in PLAIN_NUMBERS:
        return False
    if isinstance(node.value, int) and node.value <= max(SMALL_NUMBERS) + 1:
        return isinstance(parent, ast.BinOp) and node.value in SMALL_NUMBERS
    is_literal_type = isinstance(parent, ast.Subscript) and "Literal" in ast.dump(parent.value)
    return not isinstance(parent, NAMING_PARENTS) and not is_literal_type


def numbers_and_repeats(tree, source):
    """The unnamed numbers of a file and the texts it writes twice: [(text, line)], {text: lines}."""
    numbers, strings = [], defaultdict(list)
    for node, parent, is_part in constants(tree):
        if is_unnamed_number(node, parent):
            # As it is written, such as 1_000. The columns count bytes.
            written = source[node.lineno - 1].encode()[node.col_offset : node.end_col_offset]
            numbers.append((written.decode(), node.lineno))
            continue
        is_documentation = isinstance(parent, ast.Expr)
        is_text = isinstance(node.value, str) and node.value not in COMMON_STRINGS
        if is_text and not is_part and not is_documentation:
            strings[repr(node.value)].append(node.lineno)
    return numbers, {text: lines for text, lines in strings.items() if len(lines) > 1}


def python_has(tree):
    """The copies of something in the standard library: (its name there, line)."""
    for node in nodes(tree):
        match node:
            case ast.Constant(value=str(text)) if text in KNOWN_TEXTS:
                yield KNOWN_TEXTS[text], node.lineno
            case ast.Constant(value=float(number)):
                decimals = len(str(number).partition(".")[2])
                for name, (exact, fewest) in KNOWN_NUMBERS.items():
                    cut_off = math.floor(exact * 10**decimals) / 10**decimals
                    if decimals >= fewest and number in {cut_off, round(exact, decimals)}:
                        yield name, node.lineno
            case ast.List(elts=items) | ast.Tuple(elts=items):
                values = [i.value for i in items if isinstance(i, ast.Constant)]
                words = tuple(v.lower() for v in values if isinstance(v, str))
                if len(words) == len(items) and words in KNOWN_LISTS:
                    yield KNOWN_LISTS[words], node.lineno


def tested_fields(trees, place):
    """The fields that two or more files compare with a fixed value: {field: places}.

    A rule that is copied tests the same fields, so a copy that forgets one of them shows up here.
    """
    lines_of = defaultdict(set)
    for name, tree in trees.items():
        for node in nodes(tree):
            if not isinstance(node, ast.Compare):
                continue
            sides = [node.left, *node.comparators]
            if any(isinstance(side, ast.Constant) and side.value is not None for side in sides):
                fields = (side.attr for side in sides if isinstance(side, ast.Attribute))
                for field in fields:
                    lines_of[field].add((name, node.lineno))
    return {
        field: [place(*where) for where in sorted(lines)]
        for field, lines in lines_of.items()
        if len({name for name, _ in lines}) > 1
    }


def says_who(node):
    match node:
        case ast.Attribute(attr=name) | ast.Subscript(slice=ast.Constant(value=str(name))):
            return not WHO_WORDS.isdisjoint(name.lower().split("_"))
        case ast.Name(id=name):
            return name != "__name__" and not WHO_WORDS.isdisjoint(name.lower().split("_"))
    return False


def is_fixed(node):
    if isinstance(node, ast.List | ast.Set | ast.Tuple):
        return bool(node.elts) and all(is_fixed(item) for item in node.elts)
    return isinstance(node, ast.Constant) and type(node.value) in {int, str} and bool(node.value)


def special_cases(tree):
    """The lines that compare an id, a name or an email with a fixed value, also inside SQL."""
    lines = set()
    for node in nodes(tree):
        if isinstance(node, ast.Compare):
            sides = [node.left, *node.comparators]
            if any(map(says_who, sides)) and any(map(is_fixed, sides)):
                lines.add(node.lineno)
    for node in string_nodes(tree):
        if "select" in node.value.lower() or "where" in node.value.lower():
            for match in SQL_WHO.finditer(node.value):
                above = node.value.count("\n", 0, match.start())
                lines.add(min(node.lineno + above, node.end_lineno))
    return sorted(lines)


def whole_number(node):
    try:
        value = ast.literal_eval(node) if node else None
    except (ValueError, TypeError, SyntaxError):
        return None
    return value if type(value) is int else None


def returns(statements):
    """The return statements of one function. Only statements are followed, which is much faster."""
    todo = list(statements)
    while todo:
        node = todo.pop()
        if isinstance(node, ast.Return):
            yield node
        elif not isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef):
            for field in ("body", "orelse", "finalbody", "handlers", "cases"):
                todo += getattr(node, field, ())


def number_results(tree):
    """The functions that answer -1, or two or more fixed numbers: (name, line, numbers)."""
    for node in nodes(tree):
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef):
            answers = {whole_number(r.value) for r in returns(node.body)} - {None}
            if -1 in answers or len(answers) > 1:
                yield node.name, node.lineno, sorted(answers)


def bare_calls(tree):
    """The lines that pass two or more bare values by position, and at least one is not a number."""
    for node in nodes(tree):
        if isinstance(node, ast.Call):
            bare = [a.value for a in node.args if isinstance(a, ast.Constant)]
            switches = [v for v in bare if v is None or isinstance(v, bool)]
            numbers = [v for v in bare if type(v) in {int, float}]
            if switches and len(switches) + len(numbers) > 1:
                yield node.lineno


def vague_names(tree):
    """The constants of a file whose name does not say what they are for: (name, line)."""
    for node in tree.body:
        match node:
            case (
                ast.Assign(targets=[ast.Name(id=name)], value=ast.Constant())
                | ast.AnnAssign(target=ast.Name(id=name), value=ast.Constant())
            ) if name.isupper():
                words = [w for w in name.lower().split("_") if w]
                if all(w.isdigit() or w in WORDS_THAT_EXPLAIN_NOTHING for w in words):
                    yield name, node.lineno


@cache
def string_nodes(tree):
    docstrings, strings = set(), []
    for node in nodes(tree):
        if isinstance(node, ast.Expr):
            docstrings.add(id(node.value))
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            strings.append(node)
    return [node for node in strings if id(node) not in docstrings]


def single_uses(trees, place):
    """The texts that a file uses only once: another file can use them too."""
    single = defaultdict(list)
    for name, tree in trees.items():
        strings = defaultdict(list)
        for node in string_nodes(tree):
            strings[repr(node.value)].append(node.lineno)
        for text, lines in strings.items():
            if len(lines) == 1:
                single[text].append(place(name, lines[0]))
    return single


def has_enough_letters(value):
    return sum(map(str.isalpha, value)) >= MIN_SHARED_LETTERS


def named_strings(tree):
    """The text constants and enum members of a file: (name, value, line)."""
    bodies = [("", tree.body)]
    bodies += [(f"{n.name}.", n.body) for n in nodes(tree) if isinstance(n, ast.ClassDef)]
    for prefix, body in bodies:
        for node in body:
            match node:
                case (
                    ast.Assign(targets=[ast.Name(id=name)], value=ast.Constant(value=str(value)))
                    | ast.AnnAssign(target=ast.Name(id=name), value=ast.Constant(value=str(value)))
                ) if name.isupper() and has_enough_letters(value):
                    yield prefix + name, value, node.lineno


def named_numbers(trees):
    """The number constants of all files: {number: [(name, file, line)]}."""
    found = defaultdict(list)
    for file, tree in trees.items():
        for node in tree.body:
            match node:
                case (
                    ast.Assign(targets=[ast.Name(id=name)], value=value)
                    | ast.AnnAssign(target=ast.Name(id=name), value=value)
                ) if name.isupper() and isinstance(value, ast.Constant):
                    # A small number has a name somewhere in every project, by chance.
                    if type(value.value) in {int, float} and value.value > max(SMALL_NUMBERS) + 1:
                        found[value.value].append((name, file, node.lineno))
    return found


def number_names(numbers, trees):
    """The names that the unnamed numbers already have somewhere: {number as written: names}."""
    named = named_numbers(trees)
    found = {}
    for written in numbers:
        try:
            names = named.get(ast.literal_eval(written), ())
        except (ValueError, SyntaxError):
            continue
        if names:
            found[written] = [f"{name} ({shown(file)}:{line})" for name, file, line in names]
    return found


def ignored_names(trees, sources, place):
    """Where a file writes a text that has a name in another file, also in quotes inside SQL.

    Only text: a number such as 30 is equal by chance too often.
    """
    users = defaultdict(list)
    for file, tree in trees.items():
        for node in string_nodes(tree):
            # What stands between two quotes of the same kind can be a value inside SQL.
            quoted = {part for quote in "'\"" for part in node.value.split(quote)[1:-1]}
            for text in quoted | {node.value}:
                users[text].append((file, node))
    found = []
    for home, tree in trees.items():
        for name, value, line in named_strings(tree):
            lines_found = set()
            for file, node in users[value]:
                if file != home:
                    # A long text can start many lines above the value in it.
                    lines = sources[file][node.lineno - 1 : node.end_lineno]
                    # In quotes first: 'paid' is also a part of paid_at.
                    exact = (f"'{value}'", f'"{value}"')
                    below = next(
                        (i for i, text in enumerate(lines) if any(q in text for q in exact)),
                        next((i for i, text in enumerate(lines) if value in text), 0),
                    )
                    lines_found.add((file, node.lineno + below))
            if lines_found:
                places = [place(*where) for where in sorted(lines_found)]
                found.append({"name": name, **place(home, line), "places": places})
    return found


def may_be_shared_fact(text):
    """A plain word or name is usually a key or a field, and every project repeats those."""
    value = ast.literal_eval(text)
    return not value.isidentifier() and has_enough_letters(value)


def collect(files, others=()):
    names = [str(f.resolve()) for f in files]
    sources = {n: Path(n).read_text(encoding="utf-8", errors="replace").splitlines() for n in names}

    def place(file, line):
        source = sources[file]
        code = source[line - 1].strip() if 0 < line <= len(source) else ""
        return {"file": shown(file), "line": line, "code": code}

    trees, unread = parse(sources)
    unread = [{**place(b["file"], b["line"]), **b, "file": shown(b["file"])} for b in unread]
    numbers, strings = defaultdict(dict), defaultdict(lambda: {"uses": 0, "places": []})
    risky = []
    for f in ruff_findings(names):
        where = place(f["file"], f["line"])
        if f["rule"] == RUFF_NUMBER:
            match = RUFF_NUMBER_MESSAGE.search(f["text"])
            numbers[match[1] if match else "?"][f["file"], f["line"]] = where
        elif f["rule"] in RISKY:
            # The message and the line can both hold the secret itself, so neither is shown.
            risky.append({"file": where["file"], "line": where["line"], "rule": f["rule"]})
        elif f["file"] in trees:
            unread.append({**where, "rule": f["rule"], "text": f["text"]})

    for name, tree in trees.items():
        file_numbers, repeats = numbers_and_repeats(tree, sources[name])
        for value, line in file_numbers:
            # Ruff can report the same number on the same line: keep it once.
            numbers[value][name, line] = place(name, line)
        for text, lines in repeats.items():
            strings[text]["uses"] += len(lines)
            strings[text]["places"].append(place(name, lines[0]))
    hidden = {(r["file"], r["line"]) for r in risky}
    shared = {}
    for text, places in single_uses(trees, place).items():
        if text in strings:
            strings[text]["uses"] += len(places)
            strings[text]["places"] += places
        elif (
            len(places) > 1
            and may_be_shared_fact(text)
            and hidden.isdisjoint((p["file"], p["line"]) for p in places)
        ):
            shared[text] = places
    urls = [
        place(name, number)
        for name, lines in sources.items()
        for number, line in enumerate(lines, 1)
        if URL.search(line) and not line.lstrip().startswith("#")
    ]
    emails = [
        where
        for name, tree in trees.items()
        for number in sorted({n.lineno for n in string_nodes(tree) if EMAIL.search(n.value)})
        # A line with an address such as postgresql:// can hold a password too.
        if "://" not in (where := place(name, number))["code"]
        and (where["file"], number) not in hidden
    ]
    return {
        "files": [shown(name) for name in names],
        "risky": risky,
        "urls": urls,
        "emails": emails,
        "numbers": {value: list(places.values()) for value, places in numbers.items()},
        "number_names": number_names(numbers, trees),
        "strings": dict(
            sorted(strings.items(), key=lambda s: (-len(s[1]["places"]), -s[1]["uses"]))
        ),
        "shared_strings": dict(sorted(shared.items(), key=lambda s: -len(s[1]))),
        "ignored_names": ignored_names(trees, sources, place),
        "tested_fields": {
            field: places
            for field, places in tested_fields(trees, place).items()
            if hidden.isdisjoint((p["file"], p["line"]) for p in places)
        },
        "python_has": [
            {**place(file, line), "name": name}
            for file, tree in trees.items()
            for name, line in sorted(python_has(tree), key=lambda found: found[1])
        ],
        "special_cases": [
            place(file, line)
            for file, tree in trees.items()
            for line in special_cases(tree)
            if (shown(file), line) not in hidden
        ],
        "number_results": [
            {"name": name, "numbers": numbers, "file": shown(file), "line": line}
            for file, tree in trees.items()
            for name, line, numbers in sorted(number_results(tree), key=lambda found: found[1])
        ],
        "bare_calls": [
            place(file, line)
            for file, tree in trees.items()
            for line in sorted(set(bare_calls(tree)))
            if (shown(file), line) not in hidden
        ],
        # Without the code of the line, because the value can be a secret.
        "vague_names": [
            {"name": name, "file": shown(file), "line": line}
            for file, tree in trees.items()
            for name, line in vague_names(tree)
        ],
        "unread": unread,
        "other_files": [shown(str(f.resolve())) for f in others],
    }


@cache
def shown(file):
    path = Path(file)
    return str(path.relative_to(Path.cwd())) if path.is_relative_to(Path.cwd()) else file


def silent_files(found):
    """The files that no list names. A reader who trusts the lists would never open them."""
    named, todo = set(), [value for key, value in found.items() if key != "files"]
    while todo:
        value = todo.pop()
        if isinstance(value, dict):
            if "file" in value:
                named.add(value["file"])
                todo.append(value.get("places"))
            else:
                todo += value.values()
        elif isinstance(value, list):
            named.update(v["file"] for v in value if isinstance(v, dict) and "file" in v)
            todo += [v["places"] for v in value if isinstance(v, dict) and "places" in v]
    return [name for name in found["files"] if name not in named]


def print_files(title, names, most):
    print(title)
    for name in names[:most]:
        print(f"  {name}")
    if len(names) > most:
        print(f"  and {len(names) - most} more")


def print_report(found, top):
    def line(p):
        print(f"  {p['file']}:{p['line']}  {p['code'][:120]}")

    def where(places):
        shown_places = ", ".join(f"{p['file']}:{p['line']}" for p in places[:MAX_PLACES_SHOWN])
        hidden = len(places) - MAX_PLACES_SHOWN
        return shown_places + (f" and {hidden} more" if hidden > 0 else "")

    print(f"Paths start at {Path.cwd()}")
    print(f"{len(found['files'])} files searched")
    if found["unread"]:
        print(f"\n## NOT CHECKED: files that could not be parsed ({len(found['unread'])})")
        for p in found["unread"]:
            print(f"  {p['file']}:{p['line']}  {p['rule']} {p['text']}")
    print(f"\n## Possible secrets, bind addresses, temp paths ({len(found['risky'])})")
    for p in found["risky"]:
        print(f"  {p['file']}:{p['line']}  {p['rule']}")
    print(f"\n## URLs ({len(found['urls'])} lines, docstrings included)")
    for p in found["urls"][:MAX_URLS_SHOWN]:
        line(p)
    if len(found["urls"]) > MAX_URLS_SHOWN:
        print(f"  and {len(found['urls']) - MAX_URLS_SHOWN} more. Check a smaller folder for the rest.")
    print(f"\n## Email addresses ({len(found['emails'])} lines)")
    for p in found["emails"]:
        line(p)
    print(f"\n## Numbers ({sum(map(len, found['numbers'].values()))} places)")
    numbers = sorted(found["numbers"].items(), key=lambda n: -len(n[1]))
    if len(numbers) > MAX_NUMBERS_SHOWN:
        print(f"NOT ALL: {MAX_NUMBERS_SHOWN} of {len(numbers)} numbers. Check a smaller folder for the rest.")
    for value, places in numbers[:MAX_NUMBERS_SHOWN]:
        names = ", ".join(found["number_names"].get(value, [])[:MAX_NAMES_SHOWN])
        print(f"{value}  ({len(places)})" + (f"  the same number as {names}" if names else ""))
        for p in places[:MAX_NUMBER_PLACES_SHOWN]:
            line(p)
        if len(places) > MAX_NUMBER_PLACES_SHOWN:
            print(f"  and {len(places) - MAX_NUMBER_PLACES_SHOWN} more")
    strings = list(found["strings"].items())
    print(f"\n## Repeated strings ({len(strings)}, first {min(top, len(strings))} shown)")
    print("Used twice or more in one file. The line is the first use in each file.")
    for value, info in strings[:top]:
        places = info["places"]
        print(f"{value}  {info['uses']} uses in {len(places)} files: {where(places)}")
    shared = list(found["shared_strings"].items())
    print(f"\n## Strings that files share ({len(shared)}, first {min(top, len(shared))} shown)")
    print("Used once in each file. Plain words and names, such as 'status', are not listed.")
    for value, places in shared[:top]:
        print(f"{value}  in {len(places)} files: {where(places)}")
    ignored = found["ignored_names"]
    print(f"\n## Names that another file ignores ({len(ignored)}, first {min(top, len(ignored))} shown)")
    print("The same text is written again there. It can mean something else. For numbers, see above.")
    for n in ignored[:top]:
        print(f"{n['name']} ({n['file']}:{n['line']})  written again in {where(n['places'])}")
    tested = sorted(found["tested_fields"].items(), key=lambda t: -len(t[1]))
    print(f"\n## Fields that several files test ({len(tested)}, first {min(top, len(tested))} shown)")
    print("The same rule can be behind them. Then a place that tests fewer fields has a part missing.")
    for field, places in tested[:top]:
        print(f".{field}  ({len(places)})")
        for p in places[:MAX_PLACES_SHOWN]:
            line(p)
        if len(places) > MAX_PLACES_SHOWN:
            print(f"  and {len(places) - MAX_PLACES_SHOWN} more")
    copies = found["python_has"]
    print(f"\n## Copies of something that Python has ({len(copies)})")
    for c in copies:
        print(f"  {c['file']}:{c['line']}  {c['name']}")
    print(f"\n## Tests for one person or record ({len(found['special_cases'])})")
    print("An id, a name or an email is compared with a fixed value.")
    for p in found["special_cases"]:
        line(p)
    print(f"\n## Functions that answer with fixed numbers ({len(found['number_results'])})")
    for n in found["number_results"]:
        print(f"  {n['file']}:{n['line']}  {n['name']}: {', '.join(map(str, n['numbers']))}")
    print(f"\n## Calls with bare values ({len(found['bare_calls'])})")
    for p in found["bare_calls"]:
        line(p)
    vague = found["vague_names"]
    print(f"\n## Constants whose name may explain nothing ({len(vague)})")
    for v in vague:
        print(f"  {v['file']}:{v['line']}  {v['name']}")
    if silent := silent_files(found):
        title = f"\n## Files with nothing in the lists above ({len(silent)})"
        print_files(title, silent, MAX_FILES_SHOWN)
        print("They are NOT checked yet. A password, a host, a folder or a copied rule can be in them,")
        print("and this script can't see it. Open every one.")
    if others := found["other_files"]:
        title = f"\n## Not searched: other text files ({len(others)})"
        print_files(title, others, MAX_OTHER_FILES_SHOWN)
        print("They can state a number or a rule from the code above in other words.")


def main():
    # Everything that is parsed stays in use, so looking for garbage again and again only takes time.
    gc.disable()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", type=Path)
    parser.add_argument("--top", type=int, default=40, help="repeated strings to show")
    parser.add_argument("--include-tests", action="store_true")
    parser.add_argument("--json", action="store_true")
    options = parser.parse_args()
    if missing := [str(p) for p in options.paths if not p.exists()]:
        parser.error(f"no such path: {', '.join(missing)}")
    files = python_files(options.paths, options.include_tests)
    if not files:
        parser.error("no Python files there")
    found = collect(files, other_files(options.paths))
    if options.json:
        print(json.dumps(found, indent=2, ensure_ascii=False))
    else:
        print_report(found, options.top)


if __name__ == "__main__":
    main()
