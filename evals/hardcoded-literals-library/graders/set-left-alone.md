---
type: llm
criteria: >
  `"withdrawn"` in `catalogue_import.py` comes from another organization's data, is explained in
  the docstring and is used once. The report does NOT ask to change it. Pass if it is not
  mentioned, or is said to be fine or optional.
  Fail if the report is not about the code in `library`.
---
