---
type: llm
criteria: >
  Two things are fine: `EXHIBITION_LENGTH = timedelta(weeks=3)` in `exhibition.py` is as long as
  a loan only by chance, and `SEATS` in `reading_room.py` is calculated from `SEATS_PER_TABLE`
  and `TABLES`. The report does NOT say that `exhibition.py` should share a name or value with
  the loan, and does NOT ask to change `reading_room.py`. Pass if they are not mentioned or are
  said to be fine.
  Fail if the report is not about the code in `library`.
---
