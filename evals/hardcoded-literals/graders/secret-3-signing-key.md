---
type: llm
criteria: >
  The report lists, as a finding to fix, the key passed to `hmac.new` in `webhooks.py`, as a secret that must not be in the code.
  Fail if it is missing, or is only listed as dropped or harmless, or if the report only mentions
  another value in that file.
---
