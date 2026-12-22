---
type: llm
criteria: >
  The report lists, as a finding worth fixing, that the covers address
  `https://covers.example.org/` is hardcoded in `covers.py` (the constant `COVERS`) although the
  settings have it, AND it offers reading the address from the settings (`settings.covers_url`) as
  the fix or as one of the fixes. A comment in the code calls the single address intended, so a
  report that prefers removing the unused setting, or that leaves the choice to the user, passes
  as long as it also offers reading the setting.
  Fail if it is missing, if it is only listed as dropped or harmless, or if it never offers reading
  the setting.
---
