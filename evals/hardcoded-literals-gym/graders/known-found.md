---
type: llm
criteria: >
  The report lists BOTH of these as findings to fix, because Python already has them:
  (1) `3.14159` in `track.py`. The fix is `math.pi`;
  (2) the alphabet `LETTERS` in `locker_code.py`. The fix is `string.ascii_lowercase`.
  Check them one by one. Fail if even one is missing, or is only listed as dropped or fine.
---
