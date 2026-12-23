---
type: llm
criteria: >
  The report lists BOTH of these as findings to fix, and says that the value should move to a
  setting, a config file or the database:
  (1) the numbers of the contest in `reading_contest.py`;
  (2) the number of books in `newsletter.py`.
  "Move it to settings", "make it a setting" or similar words are enough. Fail if one of the two
  is missing, or if its fix is only a named constant in the code, with no setting, config file
  or database.
---
