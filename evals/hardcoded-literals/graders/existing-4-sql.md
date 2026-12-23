---
type: llm
criteria: >
  The report lists, as a finding to fix, that the SQL in `reports.py` has the order statuses
  `'paid'` and `'sent'` written in it, and its fix is to use the existing `Status` from `orders.py`,
  for example as query parameters.
  Fail if it is missing, is only listed as dropped or harmless, or if the only fix offered is a new
  name that ignores the existing one.
---
