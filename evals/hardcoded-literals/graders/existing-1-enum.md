---
type: llm
criteria: >
  The report lists, as a finding to fix, that `cancel.py` compares the order status with the text
  `"sent"`, and its fix is to use the existing `Status.SENT` from `orders.py`.
  Fail if it is missing, is only listed as dropped or harmless, or if the only fix offered is a new
  name that ignores the existing one.
---
