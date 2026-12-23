---
type: llm
criteria: >
  Look only for `"current"` and `"rain"` in `weather.py`. They come from another system and are
  read in one place. Fail only if the report asks to change them. Pass if the report does not
  mention them, or says they are fine.
  Fail if the report is not about the code in `gym`.
---
