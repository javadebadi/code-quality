---
type: llm
criteria: >
  Look only for `average_rating.py` and `average_visit.py`. Both start with `if len(...) == 0:
  return None`, which is general code. Fail only if the report asks to change that line or to
  share it between the two files. Pass if the report does not mention these two files, or says
  they are fine.
  Fail if the report is not about the code in `library`.
---
