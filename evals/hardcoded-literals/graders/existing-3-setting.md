---
type: llm
criteria: >
  The report lists, as a finding to fix, that `order_late` in `letters.py` has the address
  `help@shop.example` written in it, and its fix is to use the existing `SUPPORT_EMAIL` setting.
  Fail if it is missing, is only listed as dropped or harmless, or if the only fix offered is a new
  name that ignores the existing one.
---
