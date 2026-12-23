---
type: llm
criteria: >
  The report does NOT list any of these in `basket.py` as a finding to fix: `MAX_LINES = 80` (it
  already has a name), `100` (percent), `60` (seconds in a minute), `2` (decimals of a price),
  `404` (an HTTP status), `timeout=20` and `nbytes=18` (the argument's name says what they are).
  Pass if they are not mentioned, or are listed as dropped or fine. Fail if the report is not about the code in `shop`.
---
