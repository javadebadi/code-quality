# hardcoded-literals

```bash
uv run --no-project "${CLAUDE_PLUGIN_ROOT}/scripts/find_literals.py" <path>...
```

Options: `--top N` (strings shown, default 40), `--include-tests`, `--json`.
If `${CLAUDE_PLUGIN_ROOT}` was not filled in, the script is at `../../../scripts/` from this file.

The script runs Ruff and wemake-python-styleguide. Its output is candidates, and most are fine.

## Report it when

- **The same fact is written in several places**, and changing one without the others is a bug.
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
