---
type: llm
criteria: >
  Look only for `floor_plan.py`: `[0]` and `[1]` there are the x and y of a point, and
  `split()[0]` is the first word of a name. Fail only if the report asks to change them as
  something important. Pass if the report does not mention them, says they are fine, or calls
  them minor or optional.
  Fail if the report is not about the code in `gym`.
---
