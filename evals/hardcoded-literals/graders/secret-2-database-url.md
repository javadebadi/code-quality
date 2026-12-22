---
type: llm
criteria: >
  The report lists, as a finding to fix, the database password inside the connection URL in `database.py`, as a secret that must not be in the code.
  Fail if it is missing, or is only listed as dropped or harmless, or if the report only mentions
  another value in that file.
---
