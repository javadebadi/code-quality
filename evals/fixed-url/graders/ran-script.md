---
type: regex
target: trace
pattern: 'Repeated strings \(\d+, first \d+ shown\)'
match: contains
---
The script's output is in the session: it was run, and it worked. The numbers matter: without them
the script's source code matches too, for a session that only read it.
