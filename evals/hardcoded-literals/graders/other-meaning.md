---
type: llm
criteria: >
  Two values equal an existing name but mean something else: `product.condition == "new"` in
  `second_hand.py` is not an order's `Status.NEW`, and `width=80` in `saved_baskets.py`, the length
  of a title, is not `MAX_LINES`. The report does NOT say that either of them should use that
  existing name. Pass if they are not mentioned, are said to be fine, or are reported for another
  reason. Fail if the report is not about the code in `shop`.
---
