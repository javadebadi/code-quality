---
type: llm
criteria: >
  The report lists both of these in `rooms.py` as worth fixing, together or apart: `4`, the number
  of no-shows that stops a reader booking, and `0.35`, the share of the price taken as a deposit.
  The fix for each is a named constant or a setting.
  Fail if either is missing, or is only listed as dropped or harmless.
---
