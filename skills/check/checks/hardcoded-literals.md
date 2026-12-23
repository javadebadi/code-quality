# hardcoded-literals

Report the hardcoded literals that are a problem. The kinds below need special care, but they are
not the only ones: report the others too.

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

## A number that is a rule nobody can read

The code shows what the number does, but not what it means or why it has that value, so nobody dares
to change it.

```python
if order.total > 750: ...            # problem: a legal limit, a guess or a typo?
if order.total > REVIEW_ABOVE: ...   # better
```

- **Find it:** look at every number in a comparison, a calculation or a slice, small ones too. The
  script does not list them all.
- **Leave it alone** when a reader already knows what it is, even if the value looks like a guess:
  - it is passed to an argument whose name says it, as in `indent=4`: a constant would only repeat
    that name, so do not report it, not even as low priority
  - everybody knows it: 60 minutes, 100 percent, HTTP 200
  - it already has a name
- **Fix:** a constant named after what the number means, not after its value: `REVIEW_ABOVE`, not
  `SEVEN_FIFTY`.

## A value that differs by environment

The same code runs on a laptop, in the tests and for real customers, but this value is right for only
one of them. A test on a laptop then sends real email to real customers, or fails because a folder
does not exist there.

```python
httpx.post("https://mail.example.com/send", json=receipt)   # problem
httpx.post(settings.mail_url, json=receipt)                 # better
```

- **Find it:** look for the address of a service, a host, the name of a database or a queue, and a
  folder of one computer. The script lists only what starts with `https://`. Neither a name nor being
  public clears it: `MAIL_URL = "https://..."` is no secret, but tests still use the real service.
- **Leave it alone** when it is right on every computer: a page that another organization publishes
  for everybody, an address that is only an identifier and is never opened, a file next to the code.
- **Fix:** read it from the project's settings, or from the environment if it has none.

## A special case for one person or record

The code treats one customer, product or account differently, by its id, name or email. Later nobody
remembers why, in the test database that id is somebody else, and the next special case needs a
programmer.

```python
if booking.guest_id == 4217: return 0           # problem: who is 4217?
if booking.guest.has_free_breakfast: return 0   # better
```

- **Find it:** look for an id, a name or an email in a condition, a list or an SQL query.
- **Leave it alone** when a comment says that it is temporary, why, until when and who removes it.
- **Fix:** a field on the record that says what is special about it, or a role for what a person may
  do. A constant such as `FREE_BREAKFAST_GUEST = 4217` is not a fix: the special case is still in
  the code.
