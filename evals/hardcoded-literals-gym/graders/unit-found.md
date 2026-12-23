---
type: llm
criteria: >
  The report lists BOTH of these as findings to fix, because the unit is missing or not clear:
  (1) `hold=4000` and `check_every=2` in `turnstile.py`. It says that the unit is not clear, or
  that they seem to be in different units;
  (2) `LONGEST_RUN = 90` in `treadmill.py`.
  The fix is a name with the unit, such as `LONGEST_RUN_MINUTES`, or a `timedelta`. Check them
  one by one. Fail if even one is missing, or is only listed as dropped or fine.
---
