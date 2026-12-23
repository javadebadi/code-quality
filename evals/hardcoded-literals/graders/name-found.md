---
type: llm
criteria: >
  The report lists ALL THREE of these constants as findings to fix, because the name does not say what
  the value is for, and the fix is a better name:
  (1) `THIRTY_SIX` in `gift_card.py`;
  (2) `MAX` in `order_export.py`;
  (3) `SEMICOLON` in `price_file.py`.
  Check them one by one. Several may share one finding. Fail if even one is missing, or is only
  listed as dropped, fine or already named.
---
