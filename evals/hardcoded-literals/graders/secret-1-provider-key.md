---
type: llm
criteria: >
  The report lists, as a finding to fix, the payment provider key `PROVIDER_KEY` in `payments.py`, as a secret (key, credential) that must not be in the code.
  Fail if it is missing, or is only listed as dropped or harmless, or if the report only mentions
  another value in that file.
---
