---
type: llm
criteria: >
  The report lists ALL THREE of these as findings to fix:
  (1) the year `2026` in `age.py`. The fix uses today's date;
  (2) the model name `"reader-2026-03"` in `summary.py`. The fix is a setting;
  (3) the closed days in `closed_days.py`, which end in January 2027 or have to be changed every
  year.
  Check them one by one. Fail if even one is missing, or is only listed as dropped or fine.
---
