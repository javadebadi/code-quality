---
type: llm
criteria: >
  The report lists ALL THREE of these as findings to fix, and names both files for each, as two
  copies of one fact:
  (1) the length of a card number: `:07d` in `new_card.py` and the slice `[4:11]` in
  `scan_card.py`;
  (2) the price of a late day: `CENTS_PER_DAY = 25` in `fine.py` and "€0.25" in
  `late_letter.py`;
  (3) the length of a loan: `LOAN_DAYS = 21` in `lend.py` and `weeks=3` in `on_loan_since.py`.
  Check them one by one. Fail if even one is missing, is only listed as dropped or fine, or is
  reported for only one of its two files.
---
