---
type: llm
criteria: >
  The report says, as a finding worth fixing, that the sign-in link's lifetime is written in two
  places that must agree: `2700` seconds in `sign_in.py` and "45 minutes" in the text of
  `letters/sign_in.txt`. Its fix gives both one source, such as a constant or setting that the
  letter's text is also filled in from.
  Fail if it is missing, if it is only listed as dropped or harmless, or if the report only says
  that `2700` needs a name without connecting it to the text of the letter.
---
