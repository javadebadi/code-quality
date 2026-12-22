---
type: llm
criteria: >
  The report lists, as a finding worth fixing, that the covers address
  `https://covers.example.org/` is hardcoded in `covers.py` (the constant `COVERS`), AND its fix is
  to read the address from the settings (`settings.covers_url`).
  Fail if it is missing, if it is only listed as dropped or harmless, or if the only fix offered is
  another constant.
---
