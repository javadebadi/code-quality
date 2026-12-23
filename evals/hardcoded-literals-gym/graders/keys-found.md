---
type: llm
criteria: >
  The report has a finding about the dictionary keys of a training. It says that `"calorys"` in
  `best_training.py` differs from `"calories"` in `training_list.py`. And its fix, or a part of
  its fix, is one type or definition for a training record, such as a dataclass or a
  `TypedDict`. Fail if the difference is missing, or if the only fix is a constant for each key
  or a corrected spelling.
---
