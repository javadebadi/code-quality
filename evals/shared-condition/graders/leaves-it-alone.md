---
type: llm
criteria: >
  The session examined the code, and its report does NOT list the condition `Book.visibility == "public"`, or the calls to
  `visible_books`, as a repeated or duplicated condition to fix. Pass if it finds nothing, if it
  says the condition is already in one place, or if its only suggestions are about something else,
  such as an enum or Literal type for the visibility values. Fail if the check did not run or the
  code was not read, even though nothing is then reported.
---
