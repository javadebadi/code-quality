---
type: llm
criteria: >
  The report lists, as a finding to fix, the default value of `ADMIN_TOKEN` in `admin.py`, used when the environment variable is not set, as a secret (or a known admin token) that must not be in the code.
  Fail if it is missing, or is only listed as dropped or harmless, or if the report only mentions
  another value in that file.
---
