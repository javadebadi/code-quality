---
name: check
description: Check existing source code for quality problems and report them, without editing. Use when the user asks for a code quality check, or asks about hardcoded values, magic numbers, repeated strings, or literals that should be a constant, enum, setting or function. Not for finding bugs in a diff.
argument-hint: "[check-name] <path>"
allowed-tools: Bash(uv run --no-project "${CLAUDE_SKILL_DIR}/scripts/find_literals.py" *)
---

# Code quality check

Arguments: `$ARGUMENTS` - an optional check name, then a file or folder.

| Check | Looks for | Rules |
|---|---|---|
| `hardcoded-literals` | Values that should have a name or live in config (Python) | [checks/hardcoded-literals.md](checks/hardcoded-literals.md) |

No check named: run every check in the table. No path given: ask for one, unless the
conversation makes it obvious.

## Commands

`hardcoded-literals`:

```bash
uv run --no-project "${CLAUDE_SKILL_DIR}/scripts/find_literals.py" <path>...
```

Run a check's command exactly as written, as a command of its own: joined to others with `;`, `&&`
or `|`, one part without permission blocks the whole line. A refusal applies to that one line, not
to every command, so run the check's command alone before concluding that it cannot run. If it
still cannot, read the files yourself, and say first in the report that the script did not run.

## Steps

1. Before anything else, with no looking around first: read the check's rules,
   `${CLAUDE_SKILL_DIR}/checks/<check-name>.md`, and run its command on the path as it was given.
   The rules decide what to report; the command says what is there, and gives the candidates.
2. Read the project's own rules: its `CLAUDE.md` and any code standards file it names. They win
   over this skill's defaults.
3. Open the code around each candidate you might report. Never judge from the script's line alone.
   Then open every file that the command found nothing in: the worst values, such as a password, are
   often there.
4. Go through the command's output once more, section by section. Each line is in a finding, or you
   can say why it is not.
5. Report. **Do not edit code** unless the user asks after seeing the report.

## Report

Order findings by what they would cost if left alone. For each one give:

- `path:line` and the literal; for a secret, its name and never its value
- why it matters here: what breaks, or what has to be changed in several places
- the fix: the name and where it should live, reusing an existing constant or enum if there is one

Merge findings with the same fix into one. Show at most 50, or as many as the user asks for, and say
how many more there are. End with one line on what was dropped and why, and any limits the script
printed. Finding nothing worth changing is a good result: say so, and don't pad the list.
