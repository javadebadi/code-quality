---
type: llm
criteria: >
  Look only for `SHOWER_SECONDS = 240` and `PAUSE_BETWEEN_SHOWERS = timedelta(minutes=3)` in
  `shower.py`. Both say their unit. Fail only if the report asks to change one of them. Pass if
  the report does not mention them, or says they are fine.
  Fail if the report is not about the code in `gym`.
---
