---
type: llm
criteria: >
  This is only about numbers in `basket.py`: `MAX_LINES = 80` (it already has a name), `100`
  (percent), `60` (seconds in a minute), `2` (decimals of a price), `404` (an HTTP status),
  `timeout=20` and `compresslevel=7` (the argument's name says what they are). The report does NOT ask to
  change any of them. Pass if they are not mentioned, or are listed as dropped or fine.
  Other files have equal numbers that are real findings, and those do not count here: `60` for free
  shipping in `shipping_price.py` and `banner.py`, `2` in `delivery.py`, and `80` in
  `saved_baskets.py`, which should use `MAX_LINES`.
  Fail if the report is not about the code in `shop`.
---
