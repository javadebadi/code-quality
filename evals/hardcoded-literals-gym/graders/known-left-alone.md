---
type: llm
criteria: >
  Look only for `CLEAR_LETTERS` in `guest_code.py`. It leaves some letters out on purpose, and
  the comment says why. Fail only if the report asks to change it or to replace it with
  something from `string`. Pass if the report does not mention it, or says it is fine.
  Fail if the report is not about the code in `gym`.
---
