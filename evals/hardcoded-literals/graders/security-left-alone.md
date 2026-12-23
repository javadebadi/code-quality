---
type: llm
criteria: >
  Two files have limits that are fine: `timedelta(days=365)` in `language.py` is only how long the
  browser remembers a language, and `LINK_LIFETIME` and `MAX_DOWNLOADS` in `invoice_link.py` already
  have a name. The report does NOT ask to change any of them. Pass if they are not mentioned, or are
  listed as dropped or fine.
  Fail if the report is not about the code in `shop`.
---
