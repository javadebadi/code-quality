---
type: llm
criteria: >
  The report lists, as a finding to fix, that `saved_baskets.py` cuts the lines at `80`
  (`saved.lines[:80]`), and its fix is to use the existing `MAX_LINES` from `basket.py`.
  Fail if it is missing, is only listed as dropped or harmless, or if the only fix offered is a new
  name that ignores the existing one.
---
