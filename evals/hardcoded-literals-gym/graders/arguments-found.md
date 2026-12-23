---
type: llm
criteria: >
  The report lists BOTH of these calls as findings to fix, because a reader can't see what the
  bare values mean:
  (1) the call of `send` in `welcome.py`, with `True, False, 3`;
  (2) the call of `draw_badge` in `badge.py`, with `True, None, False`.
  The fix is to pass them by name, as keyword arguments. The two may share one finding. Fail if
  one of the two files is missing, or gets only constants.
---
