---
type: llm
criteria: >
  The report lists BOTH of these as findings to fix, and the fix for each is one shared
  function, method or property that holds the whole condition:
  (1) who may borrow, `state == "active"` and `fines_in_cents` below 800, in `self_service.py`,
  `desk.py` and `phone_app.py`. It says that `phone_app.py` does not check the fines;
  (2) which books are not needed, `copies > 2` and `loans_last_year < 5`, in `sale_table.py` and
  `swap_market.py`.
  Check them one by one. Fail if even one is missing, or if a condition gets only constants or
  an enum and stays copied.
---
