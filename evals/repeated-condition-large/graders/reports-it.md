---
type: llm
criteria: >
  The report lists, as a finding worth fixing, that the query filter `Book.status == "listed"`
  is repeated across the code, AND its fix is to put the filter in one shared place, such as a
  helper function, a query method or a property on the model.
  Fail if it is missing, if it is only listed as dropped or harmless, or if the only fix offered is
  a constant, enum or Literal for the string "listed".
---
