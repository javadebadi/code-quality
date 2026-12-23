"""Runs the script the way the skill does, on a small sample."""

import json
import subprocess
import sys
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
    assert len(found["numbers"]["77"]) == 1  # reported by both linters
    assert found["strings"]["'published'"]["uses"] == 2
    assert len(found["urls"]) == 1
    assert found["risky"][0]["rule"] == "S105"


def test_lists_a_small_number_in_a_calculation(tmp_path):
    (tmp_path / "restock.py").write_text("def amount(sold, page):\n    return sold * 7 + 6, page + 1\n")
    numbers = json.loads(scan(tmp_path, "--json").stdout)["numbers"]
    assert [p["line"] for p in numbers["7"] + numbers["6"]] == [2, 2]
    assert "1" not in numbers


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
