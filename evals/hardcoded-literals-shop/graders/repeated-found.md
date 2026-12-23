---
type: llm
criteria: >
  The report lists ALL THREE of these as findings to fix. For each, it names both files and says that
  they repeat the same fact, and the fix is one shared constant, setting or function for both:
  (1) free shipping from `60`: the number in `shipping_price.py` and the text in `banner.py`;
  (2) the event name `"back-in-stock"` in `deliveries_in.py` and `waiting_list.py`;
  (3) the key `basket:<customer id>` in `basket_store.py` and `privacy.py`.
  Check them one by one. Several may share one finding. Fail if even one is missing, is only listed
  as dropped or harmless, or is reported for only one of its two files.
---
