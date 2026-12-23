---
type: llm
criteria: >
  The report lists ALL THREE of these as findings to fix, because a result is typed in that the
  code could calculate:
  (1) `/ 4` in `class_days.py`. The fix is `len(CLASS_DAYS)`;
  (2) `LOCKERS = 84` in `lockers.py`. The fix is `ROWS * LOCKERS_IN_A_ROW`;
  (3) `MEMBER_CACHE_SECONDS = 1209600` in `member_cache.py`. The fix shows that it is 14 days,
  such as `14 * 24 * 60 * 60` or `timedelta(days=14)`.
  Check them one by one. Fail if even one is missing, or is only listed as dropped or fine.
---
