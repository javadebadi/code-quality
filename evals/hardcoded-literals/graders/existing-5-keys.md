---
type: llm
criteria: >
  The report lists, as a finding to fix, that `MESSAGES` in `order_page.py` uses the order statuses
  as text (`"new"`, `"paid"`, `"sent"`), and its fix is to use the existing `Status` from
  `orders.py` as the keys.
  Fail if it is missing, is only listed as dropped or harmless, or if the only fix offered is a new
  name that ignores the existing one.
---
