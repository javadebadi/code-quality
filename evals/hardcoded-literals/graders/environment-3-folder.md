---
type: llm
criteria: >
  The report lists, as a finding to fix, that `invoices.py` has a folder of one computer
  (`/home/robin/shop/invoices`) written in it, and its fix is to read it from a setting or the
  environment.
  Fail if it is missing, is only listed as dropped or harmless, or if the only fix offered is a
  constant in the code.
---
