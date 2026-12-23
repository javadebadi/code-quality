---
type: llm
criteria: >
  Two values look like special cases but are fine: supplier `77` in `suppliers.py`, a temporary fix
  whose comment gives the reason, the end date and the owner, and `count == 1` in `basket_label.py`,
  which only chooses between singular and plural. The report does NOT ask to change either of them.
  Pass if they are not mentioned, are said to be fine, or if the report only reminds to remove the
  temporary fix after its end date. Fail if the report is not about the code in `shop`.
---
