---
type: llm
criteria: >
  The report lists ALL FOUR of these as findings to fix, as numbers whose meaning or reason the code
  does not say, and the fix is a named constant or a setting:
  (1) `12` and `480` in `loyalty.py`;
  (2) `340` in `delivery.py`;
  (3) `3` and `8` in `restock.py`;
  (4) `40` in `reviews.py`.
  Check them one by one. Several may share one finding. Fail if even one is missing, or is only
  listed as dropped or harmless.
---
