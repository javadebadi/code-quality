---
type: llm
criteria: >
  Look only for the texts in `backup.py`: an error and a log message that only programmers read.
  Fail only if the report asks to translate or change them. Pass if the report does not mention
  them, or says they are fine.
  Fail if the report is not about the code in `gym`.
---
