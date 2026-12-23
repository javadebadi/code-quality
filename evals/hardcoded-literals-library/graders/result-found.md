---
type: llm
criteria: >
  The report lists BOTH of these as findings to fix, because a number stands for a result:
  (1) `return -1` in `queue.py` for a member who is not in the queue. The fix is `None`, an
  exception or something else that can't be used as a place, and not only a name for -1;
  (2) `return 1`, `return 2` and `return 0` in `import_member.py`. The fix is an enum, an
  exception or named results.
  Check them one by one. Fail if even one is missing, or is only listed as dropped or fine.
---
