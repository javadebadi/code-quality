---
type: llm
criteria: >
  Some constants have a good name: `A4_WIDTH_MM` and `SECONDS_PER_DAY` in `packing_slip.py` name
  something that never changes, and `MAX_LINES` in `basket.py`, `MAX_DOWNLOADS` and
  `LINK_LIFETIME` in `invoice_link.py` say what they limit. The report does NOT ask to rename or
  remove any of them. Pass if they are not mentioned, or are listed as dropped or fine. Asking other
  files to use `MAX_LINES` is right and does not fail here.
  Fail if the report is not about the code in `shop`.
---
