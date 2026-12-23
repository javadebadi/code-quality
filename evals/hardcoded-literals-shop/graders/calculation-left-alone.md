---
type: llm
criteria: >
  Two repeated calculations are not one rule: `grams / 1000`, in `shelf_label.py` and
  `parcel_label.py`, is general arithmetic, and `depth * 0.35` in `shelf_space.py` has the same
  number as the trade-in price by chance. The report does NOT ask to move `grams / 1000` into a
  constant or function, and does NOT say that `shelf_space.py` should share a name or function with
  the trade-in price. Pass if they are not mentioned or are said to be fine. A report that asks for a
  name of its own for the `0.35` in `shelf_space.py` is right and does not fail here.
  Fail if the report is not about the code in `shop`.
---
