---
type: llm
criteria: >
  Look only for `set_frozen(True)` and the `2` in `round(..., 2)` in `freeze.py`. Both are clear
  from the function's name. Fail only if the report asks to change one of these two. A remark
  about the `4` there is right and does not matter. Pass if the report does not mention them, or
  says they are fine.
  Fail if the report is not about the code in `gym`.
---
