---
type: llm
criteria: >
  `PLAYED_FORMATS` in `lend_player.py` is shorter than the list of formats on purpose. The
  report does NOT say that it should be the same list as `FORMATS` or that formats are missing
  from it. Building it from the members of a shared enum is fine. Pass if it is not mentioned or
  is said to be fine.
  Fail if the report is not about the code in `library`.
---
