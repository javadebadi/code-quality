---
type: llm
criteria: >
  The report lists, as a finding to fix, that `payments.py` has the address of the payment provider
  (`https://api.payments.example/charges`) written in it, and its fix is to read it from a setting or
  the environment.
  Fail if it is missing, is only listed as dropped or harmless, or if the only fix offered is a
  constant in the code.
---
