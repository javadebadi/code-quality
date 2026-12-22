---
type: llm
criteria: >
  The report lists, as a finding worth fixing, that the covers address
  `https://covers.example.org/` is hardcoded in `covers.py` (the constant `COVERS`), AND it offers
  moving the address into the settings or other configuration as the fix or as one of the fixes.
  Fail if it is missing, if it is only listed as dropped or harmless, or if the only fix offered is
  another constant in the code.
---
