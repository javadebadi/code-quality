---
type: llm
criteria: >
  The report lists BOTH of these as findings to fix, names both files for each, and says that
  the two lists differ:
  (1) the formats: `FORMATS` in `formats.py` has no `"braille"`, but the `Literal` in
  `new_book.py` has;
  (2) the languages: `LANGUAGES` in `letter_language.py` has no `"tr"`, but the choices in
  `member_form.py` have.
  The fix is one list that the other place uses. Check them one by one. Fail if even one is
  missing, or is only listed as dropped or fine.
---
