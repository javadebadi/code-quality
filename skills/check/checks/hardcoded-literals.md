# hardcoded-literals

```bash
uv run --no-project "${CLAUDE_PLUGIN_ROOT}/scripts/find_literals.py" <path>...
```

Run it as a command of its own, never joined to others with `;` or `&&`: one part without
permission blocks the whole line. If it could not run, say so first in the report.

Options: `--top N` (strings shown, default 40), `--include-tests`, `--json`.
If `${CLAUDE_PLUGIN_ROOT}` was not filled in, the script is at `../../../scripts/` from this file.

The script runs Ruff and wemake-python-styleguide. Its output is candidates, and most are fine.

## Report it when

- **The same fact is written in several places**, and changing one without the others is a bug.
- **Two literals must agree**, even when they look different: `range(4)` and `attempt == 3`,
  `48000` and `"48k"`. For every number in a comparison or calculation, read the whole function
  and look for its partner.
- **The same rule is copied into another app or language**, such as a threshold in the backend and
  the frontend. For each threshold that decides what a user sees, search the whole repository
  for the rule, not only the path you were given.
- **The same condition is repeated**, such as a query filter that decides who may see what. Five
  or more copies deserve one helper, however clear each one is: a forgotten copy is a leak.
- **A type or list of allowed values is defined more than once**: search for repeated `Literal[...]`,
  enums and tuples of the same strings, schemas included.
- **It differs by environment or may change**: URLs, hosts, buckets, project ids, model names → config.
- **It is a rule nobody can read**: `attempts > 5`, `score * 0.7` → a named constant.
- **It is one of a fixed set**: statuses, roles, kinds → an enum or `Literal`. Search for an
  existing one first; code that bypasses an existing enum is a strong finding.
- **The calculation has a meaning**: `price * 1.2` in two places → a function, not a constant.
- **It is a secret.** Report it first, never print its value, and say it must be rotated.

## Drop it when

- A name would only repeat the value (`TWO = 2`), or the line already explains it (`timeout=30` used once).
- It is a dictionary key, field name, column or message that merely occurs often. Repeated keys
  matter only if they show a missing dataclass or typed model; report that once, not per key.
- It is a well-known number in its usual place: HTTP statuses, 60, 24, 1024, `len(x) < 2`.
- Two equal values mean different things. Joining them would be worse than leaving them.
- It is already the definition of a constant or an entry in a data table.
