# hardcoded-literals

Report the hardcoded literals that are a problem.

## A secret in the code

A password, key or token that works, written in the code, even as a default that is used only when a
setting is missing. Everyone who can read the code can use it, and it stays in the git history after
the line is deleted.

```python
mail = SMTP("mail.example.com", "robot", "h7Kd-22xQ")        # problem
mail = SMTP("mail.example.com", "robot", os.environ["MAIL_PASSWORD"])  # better
```

- **Find it:** read every file in the path, not only those the script names. The script goes by the
  variable's name, and a secret can have any name or none, or be a small part of a longer string.
- **Leave it alone** when the value is meant to be public, or only names or describes a secret: a key
  made for browsers, a commit hash, `"api_key"` as a dictionary key.
- **Report it** first, by file, line and name. Never write the value itself, not even partly:
  in code that you quote, put `...` in its place. Check the finished report for this before you
  send it.
- **Fix:** read it from the environment or a secret store, with no fallback value, and replace the
  secret with a new one, because the old one is already known.
