---
type: llm
criteria: >
  The report lists ALL THREE of these as findings to fix, and the fix is a named constant or a
  setting:
  (1) in `sign_in_code.py`, both `4` (wrong tries) and `600` (how long a code works);
  (2) in `stay_signed_in.py`, `timedelta(days=45)` (how long somebody stays signed in);
  (3) in `new_password.py`, both `5400` (how long the link works) and `9` (shortest password).
  Check them one by one. Several may share one finding. Fail if even one number is missing, or is
  only listed as dropped, fine or harmless.
---
