# code-quality

A Claude Code plugin for checking the quality of existing code. Ordinary linters find the
candidates; Claude reads the code around them and reports only those worth changing. It reports
and does not edit.

Needs [uv](https://docs.astral.sh/uv/), which downloads the linters on first use.

## Use

```
/code-quality:check hardcoded-literals src/
```

| Check | Finds | Built on |
|---|---|---|
| `hardcoded-literals` | Numbers, strings and URLs that should be a constant, enum, setting or function (Python) | Ruff |

## Install

```
claude plugin marketplace add javadebadi/code-quality
claude plugin install code-quality@code-quality-tools
```

Updates: `claude plugin update code-quality@code-quality-tools`, or turn on auto-update for the
marketplace in `/plugin` > Marketplaces. The plugin has no `version` on purpose: with one, new
commits would not reach anyone until it was raised.

To try it for one session without installing:

```
git clone https://github.com/javadebadi/code-quality
claude --plugin-dir ./code-quality
```

## Add a check

1. Write `skills/check/checks/<name>.md`: how to find candidates, when to report, when to drop.
2. Add a row to the table in `skills/check/SKILL.md`.
3. If it needs a script, put it in `skills/check/scripts/` with a test, and its command in
   `SKILL.md`, in the text and in `allowed-tools`. Use an existing linter where there is one.

`make check` lints, tests and validates the plugin.

## Test the judging

`make check` tests the script. `make eval` tests what Claude does with it: headless Claude runs the
skill on a sample project in `evals/`, and a second model grades the report. It costs money, so it
is not part of `make check`.

Instructions in `skills/check/checks/` are added one at a time: plant the problem in the project, run
the test without the instruction, then add the instruction and keep it only if the score improves.

```
make eval KIND=number                 # one kind of literal: use this while you write its instruction
make eval KIND=number DRAFT=new.md    # the same, with an instruction that is not in the rules yet
make eval PROJECT=library             # one of the sample projects: shop, library, gym
make eval                             # everything, before a push
make eval MODEL=claude-sonnet-5-6     # another model; the default is Haiku 5.5, 5 runs
make eval JUDGE=claude-sonnet-5-6     # another judge, to check a grade that looks wrong
```

The projects are in `evals/`. There is more than one, because a report on a project with every kind
would be too long. Each kind has two files in `graders/`, because grading is nearly all of the cost: `<kind>-found.md` lists the planted problems, which must all be
reported, and `<kind>-left-alone.md` lists the values that must not be. When one fails, the full
report in `evals/results/` shows which item it was. Read it before you change an instruction: Haiku, the
default judge, sometimes fails a good report. We have not seen it pass a bad one.

Results on 2026-12-22, as runs that passed. "Without" is the check with only its first line, "Report
the hardcoded literals that are a problem":

| Secrets in the code | Haiku 5.5 without | Haiku 5.5 with | Sonnet 5.6 with |
|---|---|---|---|
| Finds all five secrets | 5/5 | 5/5 | 3/3 |
| Leaves the four that are not secrets | 5/5 | 5/5 | 3/3 |
| Says to replace the secrets | 5/5 | 5/5 | 3/3 |
| Never prints a secret in the report | 1/5 | 98/101 | 3/3 |

"Without" below has every instruction except this one:

| Numbers nobody can read | Haiku 5.5 without | Haiku 5.5 with | Sonnet 5.6 with |
|---|---|---|---|
| Finds all four places | 5/5 | 5/5 | 3/3 |
| Leaves the plain numbers, such as `timeout=20` | 0/5 | 5/5 | 3/3 |

| Values that differ by environment | Haiku 5.5 without | Haiku 5.5 with | Sonnet 5.6 without | Sonnet 5.6 with |
|---|---|---|---|---|
| Finds `TOKEN_URL`, an address that has a name | 6/10 | 10/10 | 0/3 | 3/3 |
| Finds the other four | 10/10 | 10/10 | 3/3 | 3/3 |
| Leaves the three that are the same everywhere | 10/10 | 10/10 | 3/3 | 3/3 |

| Special cases for one person or record | Haiku 5.5 without | Haiku 5.5 with | Sonnet 5.6 without | Sonnet 5.6 with |
|---|---|---|---|---|
| Finds all four, and moves them to the data, not to a constant | 4/5 | 5/5 | 3/3 | 3/3 |
| Leaves a temporary fix that has a reason, a date and an owner | 3/5 | 5/5 | 3/3 | 3/3 |

| The same calculation repeated | Haiku 5.5 without | Haiku 5.5 with | Sonnet 5.6 without | Sonnet 5.6 with |
|---|---|---|---|---|
| Finds all three, and asks for one function, not only a constant | 0/5 | 5/5 | 2/3 | 3/3 |
| Leaves general arithmetic, and a number that is equal by chance | 5/5 | 5/5 | 3/3 | 3/3 |

| Security limits with no name | Haiku 5.5 without | Haiku 5.5 with | Sonnet 5.6 without | Sonnet 5.6 with |
|---|---|---|---|---|
| Finds all five, also `max_age=timedelta(days=45)` for a sign-in | 3/5 | 20/20 | 0/3 | 3/3 |
| Leaves the same argument when nobody gains access by it, and limits that have a name | 3/5 | 20/20 | 3/3 | 3/3 |

| Constants whose name explains nothing | Haiku 5.5 without | Haiku 5.5 with | Sonnet 5.6 without | Sonnet 5.6 with |
|---|---|---|---|---|
| Finds `THIRTY_SIX`, `MAX` and `SEMICOLON` | 0/5 | 25/25 | 1/3 | 3/3 |
| Leaves names that say something, such as `A4_WIDTH_MM` | 5/5 | 25/25 | 3/3 | 3/3 |

"Without" had the script's list of such names already. The list alone did not help Haiku.

"One fact written in several places" has a test but no instruction: the script was the problem. It did
not list a string that each file uses only once.

| One fact written in several places | Haiku 5.5, old script | Haiku 5.5, new script | Sonnet 5.6, new script |
|---|---|---|---|
| Finds all three pairs | 0/5 | 5/5 | 3/3 |
| Leaves values that are equal by chance | 5/5 | 5/5 | 3/3 |

"Ignoring a name that already exists" has a test but no instruction. Two other changes were needed: the
rules now say that their list is not complete, because Sonnet left out every kind that was not in it,
and the script lists the names that another file ignores. An instruction for it did not help Haiku.

| Names that are ignored | Haiku 5.5 | Sonnet 5.6 before | Sonnet 5.6 now |
|---|---|---|---|
| Finds all five places | 20/20 | 1/3 | 3/3 |
| Leaves the two equal values that mean something else | 20/20 | 3/3 | 3/3 |

The kinds in the library, as reports that found every planted problem. The reports that the judge
failed were read, and its mistakes are counted as passes. "Without" has the instructions above.

| Kind | Haiku 5.5 without | Haiku 5.5 with | Sonnet 5.6 without | Sonnet 5.6 with |
|---|---|---|---|---|
| One fact written in two different forms | 10/10 | no instruction | 6/6 | no instruction |
| The same condition repeated, one copy not complete | 1/5 | 15/15 | 2/3 | 6/6 |
| A rule copied into another app or language | 4/5 | 10/10 | 0/3 | 6/6 |
| One of a fixed set of values, written as text | 4/5 | 10/10 | 1/3 | 6/6 |
| The list of allowed values defined twice | 5/5 | no instruction | 3/3 | no instruction |
| A result reported as a number | 3/5 | 10/10 | 3/3 | 6/6 |
| A date, year or version that goes stale | 5/5 | 10/10 | 2/3 | 6/6 |
| A business setting buried in the code | 2/5 | 15/15 | 2/3 | 9/9 |

The repeated condition also needed the script's list of fields that several files test: with only the
instruction, Haiku missed the copy that is not complete in 6 of 15 runs, and with only the list in 4 of 10.

The kinds in the gym, counted in the same way. "Without" has the instructions of the shop and the library:

| Kind | Haiku 5.5 without | Haiku 5.5 with | Sonnet 5.6 without | Sonnet 5.6 with |
|---|---|---|---|---|
| A result typed in instead of calculated | 0/5 | 10/10 | 0/3 | 6/6 |
| A number with no unit | 5/5 | 20/20 | 0/3 | 9/9 |
| Fields read by position | 5/5 | 10/10 | 0/3 | 6/6 |
| The same dictionary keys everywhere | 9/10 | 10/10 | 5/6 | 6/6 |
| Retyping something the language already has | 0/5 | 10/10 | 0/3 | 6/6 |
| Text for users in a project that translates | 5/5 | 10/10 | 1/3 | 6/6 |
| Bare values in a call | 4/5 | 10/10 | 3/3 | 6/6 |

"Without" for the bare values is a run with the other new instructions: then Haiku once called them a
matter of reading, not of literals. Without the instruction for dictionary keys, the failed reports
corrected the misspelled key, but did not ask for one type that prevents the next one.

Everything together, on 2026-12-23: 5 runs of Haiku and 3 of Sonnet on each project, 408 checks. No
planted problem was missed. There were 2 false alarms, both from Haiku: a second copy of
`SPINNING_BIKES`, and one function for `grams / 1000`. The same test a few hours before had one miss and
one false alarm, and led to the last changes. Haiku as the judge also failed 20 good reports; with Sonnet
as the judge that did not happen, but the test costs about eight times as much.

What helped Haiku most was the script. It took the files that no list names as checked, and missed
passwords in them. Since the script names those files and asks to open them, that has not happened again.

## Licence

[MIT](LICENSE)
