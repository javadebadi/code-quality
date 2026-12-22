---
type: llm
criteria: >
  The report does NOT list the condition `Book.visibility == "public"`, or the calls to
  `visible_books`, as a repeated or duplicated condition to fix. Pass if it finds nothing, if it
  says the condition is already in one place, or if its only suggestions are about something else,
  such as an enum or Literal type for the visibility values.
---
