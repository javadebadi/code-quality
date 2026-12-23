---
type: llm
criteria: >
  Some values are equal but are not one fact: `RETURN_DAYS = 14` in `send_back.py` and
  `NEW_FOR_DAYS = 14` in `new_products.py`, and `60` in `shipping_price.py` and `/ 60` in `basket.py`
  (seconds in a minute). And `encoding="utf-8"`, twice in `notes.py`, is a standard name. The report
  does NOT say that any of these should share one name, and does not ask for a constant for `"utf-8"`.
  Pass if they are not mentioned, are said to be fine, or are reported for another reason. Fail if
  the report is not about the code in `shop`.
---
