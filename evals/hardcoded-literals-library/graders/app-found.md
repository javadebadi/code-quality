---
type: llm
criteria: >
  The report lists BOTH of these as findings to fix, and says for each that Python and the web
  file have their own copy:
  (1) the number of reservations: `MAX_RESERVATIONS = 4` in `reserve.py`, but 5 in
  `web/reserve.js`. It says that the two differ;
  (2) the length of a nickname: `MAX_NICKNAME_LETTERS = 32` in `nickname.py` and
  `maxlength="32"` in `web/nickname.html`.
  Check them one by one. Fail if even one is missing, or is only listed as dropped, fine or left
  alone.
---
