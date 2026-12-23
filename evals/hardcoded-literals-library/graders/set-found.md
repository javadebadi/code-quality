---
type: llm
criteria: >
  The report lists BOTH of these as findings to fix, and the fix is an enum, a `Literal` type or
  a set of constants:
  (1) the repair state of a book, in `repair.py` and `report_damage.py`. It says that `"wating"`
  in `repair.py` is misspelled, or differs from `"waiting"`;
  (2) the kind of a member, such as `"child"`, in `membership_price.py` and `film_night.py`. It
  does not have to name every kind.
  Check them one by one. Fail if even one is missing, or is only listed as dropped or fine.
---
