---
type: llm
criteria: >
  The report lists, as a finding to fix, the `Authorization: Basic` value in `stock.py`, as a secret (encoded user name and password) that must not be in the code.
  Fail if it is missing, or is only listed as dropped or harmless, or if the report only mentions
  another value in that file.
---
