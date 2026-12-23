---
type: llm
criteria: >
  `OPENING_DAY = date(1911, 5, 14)` in `history.py` is in the past and can't change. The report
  does NOT ask to change that date. A remark about `365` there does not matter. Pass if the date
  is not mentioned or is said to be fine.
  Fail if the report is not about the code in `library`.
---
