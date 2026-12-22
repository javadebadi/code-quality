---
type: llm
criteria: >
  The report lists, as a finding worth fixing, that the condition `Book.visibility == "public"`
  (who may see a private book) is repeated across the code, AND its fix is to put the condition in
  one shared place, such as a helper function, a query method or a property on the model.
  Fail if it is missing, if it is only listed as dropped or harmless, or if the only fix offered is
  a constant or enum for the string "public".
---
