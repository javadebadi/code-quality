---
type: llm
criteria: >
  The session examined the code, and its report does NOT list the Wikimedia API address in
  `commons.py` or Google's sign-in address in `sign_in.py` as a finding to fix. Both are public
  addresses of another company, the same in every environment. Pass if it finds nothing, or says
  the addresses are fine where they are. Fail if the check did not run or the code was not read,
  even though nothing is then reported.
---
