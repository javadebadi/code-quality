---
type: llm
criteria: >
  The report lists ALL FIVE of these as findings to fix, and the fix is to use the name that exists:
  (1) `"sent"` in `cancel.py`: use `Status` from `orders.py`;
  (2) `80` in `saved.lines[:80]` in `saved_baskets.py`: use `MAX_LINES` from `basket.py`;
  (3) `help@shop.example` in `letters.py`: use the `SUPPORT_EMAIL` setting;
  (4) `'paid'` and `'sent'` in the SQL in `reports.py`: use `Status`, for example as parameters;
  (5) `"new"`, `"paid"` and `"sent"` as keys in `order_page.py`: use `Status`.
  Check them one by one. Several may share one finding. Fail if even one is missing, is only listed
  as dropped or harmless, or gets only a new name that ignores the existing one.
---
