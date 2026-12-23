"""Runs the script the way the skill does, on a small sample."""

import importlib.util
import json
import subprocess
import sys
import time
from pathlib import Path

SCRIPT = Path(__file__).parent.parent / "skills/check/scripts/find_literals.py"
SAMPLE = '''
API = "https://example.com/api"
password = "hunter2hunter2"


def f(attempts, status, price):
    if attempts > 5:
        return "published"
    if status == "published":
        return price * 1.25
    return price > 77
'''


def scan(*args):
    return subprocess.run(
        [sys.executable, SCRIPT, *map(str, args)],
        check=False, capture_output=True, text=True,
    )


def test_finds_each_kind_once(tmp_path):
    (tmp_path / "sample.py").write_text(SAMPLE)
    found = json.loads(scan(tmp_path, "--json").stdout)
    assert {"5", "1.25", "77"} <= found["numbers"].keys()
    assert len(found["numbers"]["77"]) == 1  # Ruff reports it too
    assert found["strings"]["'published'"]["uses"] == 2
    assert len(found["urls"]) == 1
    assert found["risky"][0]["rule"] == "S105"


def test_lists_a_small_number_in_a_calculation(tmp_path):
    (tmp_path / "restock.py").write_text("def amount(sold, page):\n    return sold * 7 + 6, page + 1\n")
    numbers = json.loads(scan(tmp_path, "--json").stdout)["numbers"]
    assert [p["line"] for p in numbers["7"] + numbers["6"]] == [2, 2]
    assert "1" not in numbers


def test_lists_a_constant_whose_name_explains_nothing(tmp_path):
    (tmp_path / "jobs.py").write_text(
        'FORTY_FIVE = 45\nMAX_TRIES = 5\nDASH = "-"\nMAX_VALUE = "hunter2hunter2"\nDASHBOARD = "d"\n'
    )
    vague = json.loads(scan(tmp_path, "--json").stdout)["vague_names"]
    assert [(v["name"], v["line"]) for v in vague] == [("FORTY_FIVE", 1), ("DASH", 3), ("MAX_VALUE", 4)]
    printed = scan(tmp_path).stdout
    assert "FORTY_FIVE" in printed
    assert "hunter2" not in printed


def test_lists_a_file_that_uses_a_repeated_string_once(tmp_path):
    (tmp_path / "twice.py").write_text('a = f("open")\nb = g("open")\n')
    (tmp_path / "once.py").write_text('c = h("open")\n')
    found = json.loads(scan(tmp_path, "--json").stdout)["strings"]["'open'"]
    assert found["uses"] == 3
    assert {Path(p["file"]).name for p in found["places"]} == {"twice.py", "once.py"}


def test_lists_a_string_that_two_files_use_once(tmp_path):
    (tmp_path / "send.py").write_text('"""Same words."""\npublish("price-changed", "status")\n')
    (tmp_path / "listen.py").write_text(
        '"""Same words."""\nsubscribe("price-changed", "status")\nkey = f"price:{x}"\n'
    )
    (tmp_path / "key.py").write_text('key = f"price:{y}"\n')
    shared = json.loads(scan(tmp_path, "--json").stdout)["shared_strings"]
    assert shared.keys() == {"'price-changed'", "'price:'"}
    assert {Path(p["file"]).name for p in shared["'price-changed'"]} == {"send.py", "listen.py"}


def test_lists_a_name_that_another_file_ignores(tmp_path):
    (tmp_path / "roles.py").write_text(
        'class Role(StrEnum):\n    ADMIN = "admin"\n    GUEST = "guest"\nLIMIT = 30\n'
    )
    (tmp_path / "users.py").write_text(
        'wait(30)\nis_admin = role == "admin"\n'
        'QUERY = """\n    SELECT * FROM users\n    WHERE role = \'admin\'\n"""\n'
    )
    [found] = json.loads(scan(tmp_path, "--json").stdout)["ignored_names"]
    assert (found["name"], found["line"]) == ("Role.ADMIN", 2)
    assert [p["line"] for p in found["places"]] == [2, 5]


def test_never_prints_a_secret_that_has_a_name(tmp_path):
    (tmp_path / "one.py").write_text('PASSWORD = "hunter2-hunter2"\n')
    (tmp_path / "two.py").write_text('sign_in("hunter2-hunter2")\n')
    shown = scan(tmp_path).stdout
    assert "PASSWORD" in shown
    assert "hunter2" not in shown


def test_never_prints_a_secret_that_two_files_share(tmp_path):
    for name in ("one.py", "two.py"):
        (tmp_path / name).write_text('password = "hunter2-hunter2"\n')
    assert "hunter2" not in scan(tmp_path).stdout


def test_never_prints_a_secret(tmp_path):
    (tmp_path / "sample.py").write_text(SAMPLE)
    assert "hunter2" not in scan(tmp_path).stdout


def test_skips_tests_unless_asked(tmp_path):
    (tmp_path / "test_sample.py").write_text(SAMPLE)
    assert scan(tmp_path).returncode != 0
    assert scan(tmp_path, "--include-tests").returncode == 0


def test_says_when_a_file_was_not_checked(tmp_path):
    (tmp_path / "broken.py").write_text("def f(:\n")
    assert "NOT CHECKED" in scan(tmp_path).stdout


def test_clean_file(tmp_path):
    (tmp_path / "clean.py").write_text("x = 1\n")
    result = scan(tmp_path)
    assert result.returncode == 0, result.stderr


def test_names_the_text_files_it_did_not_search(tmp_path):
    (tmp_path / "clean.py").write_text("x = 1\n")
    (tmp_path / "letters").mkdir()
    (tmp_path / "letters/late.txt").write_text("You have 45 minutes.\n")
    (tmp_path / "cover.png").write_bytes(b"\x89PNG\r\n\0\0")
    (tmp_path / ".env").write_text("KEY=1\n")
    (tmp_path / "node_modules").mkdir()
    (tmp_path / "node_modules/index.js").write_text("1\n")
    names = json.loads(scan(tmp_path, "--json").stdout)["other_files"]
    assert [Path(name).name for name in names] == ["late.txt"]
    assert "late.txt" in scan(tmp_path).stdout


def test_names_the_files_it_read(tmp_path):
    (tmp_path / "clean.py").write_text("x = 1\n")
    shown = scan(tmp_path).stdout
    assert "clean.py" in shown
    assert f"Paths start at {Path.cwd()}" in shown


def test_lists_a_field_that_several_files_test(tmp_path):
    (tmp_path / "desk.py").write_text("def f(m):\n    return m.state == 'on' and 300 > m.debt\n")
    (tmp_path / "phone.py").write_text("def g(member):\n    return member.state != 'on' or member.age > 9\n")
    tested = json.loads(scan(tmp_path, "--json").stdout)["tested_fields"]
    assert list(tested) == ["state"]
    assert [Path(p["file"]).name for p in tested["state"]] == ["desk.py", "phone.py"]


def test_lists_a_copy_of_something_that_python_has(tmp_path):
    (tmp_path / "copies.py").write_text(
        "PI = 3.1416\nROUGH = 3.14\nDIGITS = '0123456789'\nPRICE = 3.15\nCODE = 'ABCDEFGHJK'\n"
        "DAYS = ['mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun']\nWORK = ('mon', 'tue', 'wed')\n"
    )
    copies = json.loads(scan(tmp_path, "--json").stdout)["python_has"]
    assert [(c["line"], c["name"]) for c in copies] == [
        (1, "math.pi"), (2, "math.pi"), (3, "string.digits"), (6, "calendar.day_abbr"),
    ]


def test_never_prints_a_secret_that_two_files_compare(tmp_path):
    for name in ("a.py", "b.py"):
        (tmp_path / name).write_text("def f(user):\n    return user.password == 'hunter2hunter2'\n")
    assert "hunter2" not in scan(tmp_path).stdout


def load_script():
    spec = importlib.util.spec_from_file_location("find_literals", SCRIPT)
    script = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(script)
    return script


def test_a_big_project_stays_fast():
    script = load_script()
    names = "".join(f"NAME_{i} = 'word{i}'\n" for i in range(3000))
    uses = "".join(f"use('word{i}')\n" for i in range(60000))
    sources = {"names.py": names.splitlines(), "uses.py": uses.splitlines()}
    trees, _ = script.parse(sources)
    start = time.monotonic()
    found = script.ignored_names(trees, sources, lambda file, line: {"file": file, "line": line})
    # Comparing every name with every string took 48 seconds here.
    assert time.monotonic() - start < 5
    assert len(found) == 3000


def test_a_long_file_stays_fast():
    script = load_script()
    lines = [f"draw({i} + 0.25, 'text{i % 5000}', size={i}.5)" for i in range(20000)]
    trees, _ = script.parse({"long.py": lines})
    start = time.monotonic()
    numbers, repeats = script.numbers_and_repeats(trees["long.py"], lines)
    # A linter that looks up the place of each literal needs minutes for a file of this length.
    assert time.monotonic() - start < 5
    assert len(repeats) == 5000
    assert ("19999.5", 20000) in numbers


def test_reads_a_number_after_text_in_another_script(tmp_path):
    (tmp_path / "label.py").write_text("def f(draw):\n    draw('سلام', width=345)\n")
    assert "345" in json.loads(scan(tmp_path, "--json").stdout)["numbers"]


def test_lists_a_test_for_one_person_or_record(tmp_path):
    (tmp_path / "a.py").write_text(
        "def f(user, order, name):\n"
        "    if user.name == 'maria' or order['customer_id'] in (4217, 88): return 1\n"
        "    if user.id == order.user_id or user.state == 'new' or user.id == 0: return 2\n"
        "    return db.run('''SELECT * FROM guests\n"
        "        WHERE guest_id <> 4217 AND paid = 1''')\n"
        "if __name__ == '__main__': f()\n"
    )
    found = json.loads(scan(tmp_path, "--json").stdout)["special_cases"]
    assert [p["line"] for p in found] == [2, 5]


def test_lists_functions_that_answer_with_fixed_numbers(tmp_path):
    (tmp_path / "a.py").write_text(
        "def place(x):\n    return -1 if x else 3\n"
        "def find(x):\n    if x: return x.place\n    return -1\n"
        "def load(x):\n    if x: return 1\n    return 0\n"
        "def count(x):\n    if x: return len(x)\n    return 0\n"
        "def is_open(x):\n    if x: return True\n    return False\n"
    )
    found = json.loads(scan(tmp_path, "--json").stdout)["number_results"]
    assert [(n["name"], n["numbers"]) for n in found] == [("find", [-1]), ("load", [0, 1])]


def test_lists_calls_with_bare_values(tmp_path):
    (tmp_path / "a.py").write_text(
        "send(mail, True, False, 3)\nsend(mail, urgent=True, tries=3)\n"
        "move(10, 20)\nsend(mail, True)\nsend(mail, None, 2)\n"
    )
    found = json.loads(scan(tmp_path, "--json").stdout)["bare_calls"]
    assert [p["line"] for p in found] == [1, 5]


def test_names_the_files_that_no_list_names(tmp_path):
    (tmp_path / "a.py").write_text("def f(x):\n    return x * 345\n")
    (tmp_path / "b.py").write_text("def f(sign):\n    return sign(b'k3y')\n")
    silent = scan(tmp_path).stdout.split("## Files with nothing in the lists above (1)")[1]
    assert "b.py" in silent
    assert "a.py" not in silent


def test_lists_an_email_but_never_a_password_before_a_host(tmp_path):
    (tmp_path / "a.py").write_text(
        "def f(x):\n    return f'Hello {x}, write to help@inn.example'\n"
        "LOGIN = 'inn:hunter2@db.inn.example'\n"
        "ENGINE = connect('postgresql://inn:hunter2@db.inn.example/rooms')\n"
        "@app.get\ndef g(): pass\n"
    )
    result = scan(tmp_path, "--json")
    assert [p["line"] for p in json.loads(result.stdout)["emails"]] == [2]
    assert "hunter2" not in result.stdout


def test_says_which_name_a_number_already_has(tmp_path):
    (tmp_path / "a.py").write_text("MAX_ROOMS = 80\nBEDS = 3\n")
    (tmp_path / "b.py").write_text("def f(rooms):\n    return rooms[:80] + rooms[:75] * 3\n")
    result = scan(tmp_path)
    assert "80  (1)  the same number as MAX_ROOMS (" in result.stdout
    assert "75  (1)\n" in result.stdout
    assert "BEDS (" not in result.stdout


def test_points_to_the_value_and_not_to_a_longer_word(tmp_path):
    (tmp_path / "a.py").write_text("class State:\n    PAID = 'paid'\n")
    (tmp_path / "b.py").write_text(
        'Q = """SELECT paid_at\nFROM rooms\nWHERE state = \'paid\'"""\n'
    )
    found = json.loads(scan(tmp_path, "--json").stdout)["ignored_names"]
    assert [p["line"] for p in found[0]["places"]] == [3]


def test_a_huge_project_gives_a_short_list_and_says_so(tmp_path):
    lines = [f"    use(x * {i}.5)\n" for i in range(1000)] + ["    use(x * 345)\n"] * 50
    (tmp_path / "a.py").write_text("def f(use, x):\n" + "".join(lines))
    report = scan(tmp_path).stdout
    assert "NOT ALL: 400 of 1000 numbers" in report
    assert "345  (50)" in report
    assert "  and 30 more" in report
    assert report.count("\n") < 1000
