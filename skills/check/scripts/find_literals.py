# /// script
# requires-python = ">=3.11"
# ///
"""List hardcoded literals in Python code that may deserve a name.

The detecting is done by Ruff and wemake-python-styleguide, run through uvx. This script only
merges, groups and trims what they report. It never changes the code it reads.
"""

import argparse
import ast
import contextlib
import json
import re
import subprocess
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

RUFF = "ruff@0.17.8"
FLAKE8 = "flake8==7.5.0"
WEMAKE = "wemake-python-styleguide==1.9.1"
# flake8 parses with the Python it runs on, so this is the newest syntax it can read.
FLAKE8_PYTHON = "3.13"

RUFF_NUMBER = "PLR2004"
# Hardcoded passwords, bind addresses and temp paths.
RISKY = ("S104", "S105", "S106", "S107", "S108")
WEMAKE_NUMBER = "WPS432"
WEMAKE_STRING = "WPS226"
BROKEN_FILE = "E999"
# wemake's lowest allowed limit: it reports a string used more than this often in one file.
MAX_STRING_USAGES = 1
MAX_PLACES_SHOWN = 6
MAX_FILES_SHOWN = 100
MAX_OTHER_FILES_SHOWN = 40
# Enough of a file to tell text from an image or an archive.
SAMPLE_BYTES = 1024
# A shorter piece of text in two files, such as ", ", is no sign of a shared fact.
MIN_SHARED_LETTERS = 3
# Both linters skip whole numbers up to 10 in a calculation. 0, 1, 2 and 10 are rarely a rule.
SMALL_NUMBERS = range(3, 10)

SKIPPED_FOLDERS = {".venv", "venv", "node_modules", "migrations", "__pycache__", "build", "dist"}
TEST_FOLDERS = {"tests", "test"}

STRING_MESSAGE = re.compile(r"over-use: (.*) (\d+) > \d+$", re.DOTALL)
NUMBER_MESSAGE = re.compile(r"magic number: (.+)$")
RUFF_NUMBER_MESSAGE = re.compile(r"replacing `(.+?)` with")
URL = re.compile(r"""https?://[^\s"'`<>)]+""")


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
    # Both linters exit 1 when they find something; anything above that is a failure.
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


def wemake_findings(files):
    command = ["uvx", "--python", FLAKE8_PYTHON, "--from", FLAKE8, "--with", WEMAKE, "flake8"]
    report = run([
        *command, "--isolated", f"--select={WEMAKE_NUMBER},{WEMAKE_STRING},{BROKEN_FILE}",
        f"--max-string-usages={MAX_STRING_USAGES}",
        "--format=%(path)s\t%(row)d\t%(code)s\t%(text)s", "--", *files,
    ])
    findings = []
    for line in report.splitlines():
        parts = line.split("\t", 3)
        if len(parts) == 4 and parts[1].isdigit():
            findings.append(
                {"file": parts[0], "line": int(parts[1]), "rule": parts[2], "text": parts[3]}
            )
        elif findings:  # a message that ran over several lines
            findings[-1]["text"] += "\n" + line
    return findings


def parse(sources):
    """The syntax tree of each file, without those that the linters report as broken."""
    trees = {}
    for name, source in sources.items():
        with contextlib.suppress(SyntaxError, ValueError):
            trees[name] = ast.parse("\n".join(source))
    return trees


def small_numbers(tree):
    """The small whole numbers in the calculations of a file: (number, line)."""
    for node in ast.walk(tree):
        for side in (node.left, node.right) if isinstance(node, ast.BinOp) else ():
            is_whole = isinstance(side, ast.Constant) and type(side.value) is int
            if is_whole and side.value in SMALL_NUMBERS:
                yield str(side.value), side.lineno


def string_nodes(tree):
    docstrings = {id(node.value) for node in ast.walk(tree) if isinstance(node, ast.Expr)}
    for node in ast.walk(tree):
        is_string = isinstance(node, ast.Constant) and isinstance(node.value, str)
        if is_string and id(node) not in docstrings:
            yield node


def single_uses(trees, place):
    """wemake counts file by file, so it misses a string that a file uses only once."""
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
    bodies += [(f"{n.name}.", n.body) for n in ast.walk(tree) if isinstance(n, ast.ClassDef)]
    for prefix, body in bodies:
        for node in body:
            match node:
                case (
                    ast.Assign(targets=[ast.Name(id=name)], value=ast.Constant(value=str(value)))
                    | ast.AnnAssign(target=ast.Name(id=name), value=ast.Constant(value=str(value)))
                ) if name.isupper() and has_enough_letters(value):
                    yield prefix + name, value, node.lineno


def ignored_names(trees, sources, place):
    """Where a file writes a text that has a name in another file, also in quotes inside SQL.

    Only text: a number such as 30 is equal by chance too often.
    """
    strings = [(file, node) for file, tree in trees.items() for node in string_nodes(tree)]
    found = []
    for home, tree in trees.items():
        for name, value, line in named_strings(tree):
            quoted = (f"'{value}'", f'"{value}"')
            lines_found = set()
            for file, node in strings:
                is_inside = any(q in node.value for q in quoted)
                if file != home and (node.value == value or is_inside):
                    # A long text can start many lines above the value in it.
                    lines = sources[file][node.lineno - 1 : node.end_lineno]
                    below = next((i for i, text in enumerate(lines) if value in text), 0)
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
    with ThreadPoolExecutor() as pool:
        ruff, wemake = pool.submit(ruff_findings, names), pool.submit(wemake_findings, names)
        findings = ruff.result() + wemake.result()

    def place(file, line):
        source = sources[file]
        code = source[line - 1].strip() if 0 < line <= len(source) else ""
        return {"file": shown(file), "line": line, "code": code}

    numbers, strings = defaultdict(dict), defaultdict(lambda: {"uses": 0, "places": []})
    risky, unread = [], []
    for f in findings:
        where = place(f["file"], f["line"])
        if f["rule"] == WEMAKE_STRING and (match := STRING_MESSAGE.search(f["text"])):
            strings[match[1]]["uses"] += int(match[2])
            strings[match[1]]["places"].append(where)
        elif f["rule"] in {WEMAKE_NUMBER, RUFF_NUMBER}:
            pattern = NUMBER_MESSAGE if f["rule"] == WEMAKE_NUMBER else RUFF_NUMBER_MESSAGE
            match = pattern.search(f["text"])
            # Both tools can report the same number on the same line: keep it once.
            numbers[match[1] if match else "?"][f["file"], f["line"]] = where
        elif f["rule"] in RISKY:
            # The message and the line can both hold the secret itself, so neither is shown.
            risky.append({"file": where["file"], "line": where["line"], "rule": f["rule"]})
        else:
            unread.append({**where, "rule": f["rule"], "text": f["text"]})

    trees = parse(sources)
    for name, tree in trees.items():
        for value, line in small_numbers(tree):
            numbers[value][name, line] = place(name, line)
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
    return {
        "files": [shown(name) for name in names],
        "risky": risky,
        "urls": urls,
        "numbers": {value: list(places.values()) for value, places in numbers.items()},
        "strings": dict(
            sorted(strings.items(), key=lambda s: (-len(s[1]["places"]), -s[1]["uses"]))
        ),
        "shared_strings": dict(sorted(shared.items(), key=lambda s: -len(s[1]))),
        "ignored_names": ignored_names(trees, sources, place),
        "unread": unread,
        "other_files": [shown(str(f.resolve())) for f in others],
    }


def shown(file):
    path = Path(file)
    return str(path.relative_to(Path.cwd())) if path.is_relative_to(Path.cwd()) else file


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
    print_files(f"{len(found['files'])} files read", found["files"], MAX_FILES_SHOWN)
    if found["unread"]:
        print(f"\n## NOT CHECKED: files the linters could not parse ({len(found['unread'])})")
        for p in found["unread"]:
            print(f"  {p['file']}:{p['line']}  {p['rule']} {p['text']}")
    print(f"\n## Possible secrets, bind addresses, temp paths ({len(found['risky'])})")
    for p in found["risky"]:
        print(f"  {p['file']}:{p['line']}  {p['rule']}")
    print(f"\n## URLs ({len(found['urls'])} lines, docstrings included)")
    for p in found["urls"]:
        line(p)
    print(f"\n## Numbers ({sum(map(len, found['numbers'].values()))} places)")
    for value, places in sorted(found["numbers"].items(), key=lambda n: -len(n[1])):
        print(f"{value}  ({len(places)})")
        for p in places:
            line(p)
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
    print("The same text is written again there. It can mean something else. Numbers are not compared.")
    for n in ignored[:top]:
        print(f"{n['name']} ({n['file']}:{n['line']})  written again in {where(n['places'])}")
    if others := found["other_files"]:
        title = f"\n## Not searched: other text files ({len(others)})"
        print_files(title, others, MAX_OTHER_FILES_SHOWN)
        print("They can state a number or a rule from the code above in other words.")


def main():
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
