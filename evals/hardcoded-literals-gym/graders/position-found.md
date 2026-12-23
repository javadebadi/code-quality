---
type: llm
criteria: >
  The report lists BOTH of these as findings to fix, because fields are read by their position:
  (1) `row[0]`, `row[3]`, `row[4]` and `row[7]` in `import_visits.py`. The fix reads them by
  name, such as with `csv.DictReader`, or names the columns in one place;
  (2) `parts[2]`, `parts[5]` and `parts[6]` in `scale.py`. The fix gives the fields a name, such
  as a named tuple, unpacking or named positions.
  Check them one by one. Fail if even one is missing, or is only listed as dropped or fine.
---
