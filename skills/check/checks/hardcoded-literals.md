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
  - it already has a name that says what it is for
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

## The same calculation repeated

Two places work out the same thing with their own copy of the formula. The rule changes, or gets an
exception, and only one copy follows, so a customer sees two different results.

```python
total = sum(item.price for item in items) * 1.2    # cart.py: problem
line = f"{item.name}: {item.price * 1.2:.2f}"      # invoice.py: the same tax, a second copy
line = f"{item.name}: {with_tax(item.price):.2f}"  # better, in both
```

- **Find it:** when a calculation has a number of its own, search the other files for that number,
  also in SQL. The copy can be written another way, such as `* 1.2` and `* 120 / 100`.
- **Leave it alone** when it is general arithmetic, such as minutes from seconds, or when the number
  is equal by chance and the results mean different things.
- **Fix:** one function that every place calls. A constant alone is not enough: the formula is still
  copied. SQL can't call the function, so give it the same constant as a parameter.

## A security limit with no name

How long a code, a link or a sign-in works, how many tries somebody gets, how short a password may be.
A review has to find these limits, and nobody can search for a bare `900`. If one copy is changed and
another is not, the old limit still works there.

```python
door.give_key(guest, valid_for=timedelta(hours=36))   # problem
door.give_key(guest, valid_for=ROOM_KEY_LIFETIME)     # better
```

- **Find it:** look at every number in code about signing in, passwords, codes, links and
  permissions. Here an argument's name is not enough: `valid_for=` says what the number does, but the
  limit still can't be found or changed in one place.
- **Leave it alone** when it already has a name, or when nobody gains access by it, such as how long a
  browser keeps a picture.
- **Fix:** a constant named after what it limits, used by every place that has the same limit.

## A constant whose name explains nothing

The name repeats the value, or fits any value, so the reader still does not know what it is for. When
the value changes, the name is wrong.

```python
FOURTEEN = 14                 # problem
FREE_CANCELLATION_DAYS = 14   # better
```

- **Find it:** read the name of every constant without its value, and ask what the value is for. A
  number in words, or a bare `LIMIT` or `VALUE`, does not say. `HYPHEN = "-"` does not either: it says
  what the value is, not what it is for. The script lists such names, but not all of them.
- **Leave it alone** when the name says something that never changes, such as `MINUTES_PER_HOUR`.
- **Fix:** rename it after what the value is for.
## The same condition repeated

Several places ask the same question, each with its own copy of the condition. One copy is changed, or
was never complete, and then the places give different answers.

```python
if guest.paid and guest.nights >= 3: print_voucher(guest)   # desk.py
if guest.nights >= 3: show_voucher(guest)                   # website.py: problem, `paid` is missing
if guest.earned_voucher: ...                                # better, in both
```

- **Find it:** the script lists the fields that several files test. Compare those lines: a place that
  tests only a part of the condition is the worst copy, because it is already wrong. Name every place
  in the finding, and say which part is missing where. Copies can be turned around: `< 3` and `>= 3`.
- **Leave it alone** when it is a general check, such as whether a list is empty.
- **Fix:** one function or property for the whole condition. A constant for the number or an enum for
  the text is not enough: the condition is still copied.
## A rule copied into another app or language

A web page, a template or a settings file has its own copy of a rule in the Python code. The page then
accepts what the server refuses, and no Python tool sees it.

```html
<input type="number" name="guests" max="3">                 <!-- MAX_GUESTS = 3 in Python: problem -->
<input type="number" name="guests" max="{{ max_guests }}">  <!-- better -->
```

- **Find it:** open every file that the script lists under "Not searched", and compare each number and
  list in it with the Python code. Report a copy that is equal today too: nothing keeps it equal.
- **Leave it alone** when it is equal by chance and means something else, or when a test compares the
  two copies.
- **Fix:** keep it in Python, and send it to the page.
## One of a fixed set of values, written as text

A typo in a text is not an error. The comparison is false, nothing happens, and nobody is told.

```python
if room.state == "cleand": offer(room)          # problem: never true
if room.state == RoomState.CLEANED: offer(room)  # better: a typo is an error
```

- **Find it:** look for texts that a field such as a state, a kind or a role is compared with or set to.
  Collect the values of each field from all files, and look for one that is spelled differently.
  Report every field, with all its places, also when nothing is misspelled yet.
- **Leave it alone** when the text comes from another system and is used in one place.
- **Fix:** one enum for each field.
## A result reported as a number

`-1` for "not found" is still a number, so a caller can add it up or compare it, and the answer is
wrong with no error. And nobody knows what a returned `2` means without opening the function.

```python
return -1     # problem: no room is free
return None   # better, or raise NoRoomFree
```

- **Find it:** look at every `return` of a plain number, and ask if it is an amount or says how it went.
- **Leave it alone** when it is an agreed standard, such as an HTTP status or a program's exit code.
- **Fix:** `None` or an exception for something missing, and an enum or exceptions for several results.
  `NO_ROOM = -1` is not a fix: it can still be added up.
## A date, year or version that goes stale

It is right on the day it is written, and later it is wrong without anybody touching the code.

```python
if passport.expires.year <= 2026: warn(guest)         # problem
if passport.expires.year <= today.year: warn(guest)   # better
```

- **Find it:** look for this year, a list of dates that ends, and the version of a model or a service.
  An argument's name does not clear it: `api_version="2026-01"` is clear, but it is switched off one day.
- **Leave it alone** when the date is in the past and can't change, such as the day a law began.
- **Fix:** today's date for a year, a setting for a version, and for a list of dates a rule or data that
  somebody can edit without a programmer.
## A business setting buried in the code

People who are not programmers want to change this value often, and each time somebody has to find the
line, change it, test it and release it.

```python
price *= 1.15                    # "The manager sets this every summer": problem
price *= settings.summer_factor  # better
```

- **Find it:** look for a comment or docstring that says who changes a value or how often, and for the
  numbers of offers, contests and campaigns.
- **Leave it alone** when nothing says that it changes. A constant is enough then, because too many
  settings is a problem too.
- **Fix:** a setting, a config file or the database. Do not suggest a constant: it still needs a release.

## A result typed in instead of calculated

Somebody worked a number out by hand and typed the result. What it was worked out from changes, and the
number stays the same.

```python
NIGHTS = ("fri", "sat", "sun")
price_per_night = total / 3             # problem
price_per_night = total / len(NIGHTS)   # better
```

- **Find it:** for every number, ask if the code could work it out: the length of a list, two constants
  multiplied, a time of hours or days in seconds. A good name does not clear it: nobody can see that
  `KEY_LIFETIME_SECONDS = 259200` is three days, or that a digit in it is wrong.
- **Leave it alone** when it does not follow from anything else in the code, or when everybody knows
  it, such as `SECONDS_PER_HOUR = 3600`. A few minutes in seconds are easy to read too, so
  `WAIT_SECONDS = 300` stays as it is.
- **Fix:** write the calculation, such as `len(NIGHTS)` or `3 * 24 * 60 * 60`.

## A number with no unit

One reader takes it for seconds and another for milliseconds. The result is a thousand times too much,
with no error.

```python
heater.run(45)                      # problem: seconds or minutes?
heater.run(timedelta(minutes=45))   # better
```

- **Find it:** look at every number and constant for a time, a size, a weight, a distance or money. A
  name that says what it is for is not enough: `LONGEST_STAY = 30` can be days or nights. In one call,
  two numbers can even have two different units.
- **Leave it alone** when the name or the type says the unit, as in `wait_seconds=5`, when it counts
  things, or when a well-known library decides the unit, as in `time.sleep(5)` or a timeout in
  `requests`: its documentation says seconds, and a finding helps nobody.
- **Fix:** put the unit in the name, or use a type that has one, such as `timedelta`.

## Fields read by position

`row[4]` does not say what is there. When the file gets a new column in the middle, the code reads the
wrong one, with no error if that holds the same kind of value.

```python
Guest(name=row[0], room=row[4])            # problem
Guest(name=row["name"], room=row["room"])  # better, with csv.DictReader
```

- **Find it:** look for numbers in square brackets after a row, a line that was split, or a tuple. The
  name next to it does not clear it: `room=row[4]` says what should be there, not that it is there.
- **Leave it alone** when it is only the first or the last item, or a pair such as `x, y`.
- **Fix:** read the fields by name, with `csv.DictReader` or a named tuple, or unpack them into names.

## The same dictionary keys everywhere

Several functions read the same kind of record by its keys. Nothing checks a key, so a misspelled one
fails only when that line runs.

```python
total += booking["price"]   # and the same keys in four more files: problem
total += booking.price      # better: Booking is a dataclass
```

- **Find it:** look for keys that several files read from the same kind of record, and compare how they
  are spelled.
- **Leave it alone** when the data comes from another system and is read in one place.
- **Fix:** one dataclass or `TypedDict` for the record. Report it once for the record, with all its
  files. A constant for each key, or only a corrected spelling, does not stop the next mistake.

## Retyping something the language already has

A copy that is typed by hand can be less exact, or can have a mistake that nobody sees.

```python
if char in "0123456789": ...    # problem
if char in string.digits: ...   # better
```

- **Find it:** the script lists the common copies. Look for others too: numbers from mathematics, alphabets,
  and names of days or months. A good name does not clear it: `DIGITS = "0123456789"` is still a copy.
- **Leave it alone** when it is different on purpose and the code says so.
- **Fix:** take it from the standard library: `math`, `string`, `calendar`, `http`.

## Text for users in a project that translates

The other texts are translated, but this one is written in the code, so some users read it in a language
that they did not choose.

```python
return "Your room is ready"                       # problem, if other texts use translate()
return translate("room_ready", guest.language)    # better
```

- **Find it:** first see if the project translates its texts: a function such as `translate` or
  `gettext`, or files with the same texts in several languages. If it does, look for sentences for
  users in the other files.
- **Leave it alone** when the project has only one language, and when only programmers read the text,
  such as a log message or an error in the code.
- **Fix:** put the sentence with the other translations.

## Bare values in a call

`True, None, 2` in a call do not say what they mean. When two of them change places, nothing fails.

```python
book_room(guest, True, False, 2)                          # problem
book_room(guest, breakfast=True, parking=False, beds=2)   # better
```

- **Find it:** the script lists the calls. It is about literals too, not only about how the code reads.
- **Leave it alone** when the function takes no names, as many functions of Python itself.
- **Fix:** pass them by name. A constant for each value is not needed.
