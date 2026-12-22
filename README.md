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
| `hardcoded-literals` | Numbers, strings and URLs that should be a constant, enum, setting or function (Python) | Ruff, wemake-python-styleguide |

## Which model to use

The skill uses the model your session is on; change it with `/model`. Results of `make eval` on
2026-12-22, graded by Opus 5.6:

| Case | Haiku 5.5 | Sonnet 5.6 | Sonnet 5.5 * | Opus 5.6 * |
|---|---|---|---|---|
| `repeated-condition` | 5/5 | 3/3 | 3/3 | 3/3 |
| `repeated-condition-large` | 5/5 | 3/3 | 3/3 | 3/3 |
| `shared-condition` | 3/3 | 3/3 | 1/3 | 3/3 |
| `url-in-config` | 3/3 | 3/3 | not run | not run |
| `url-missing-from-config` | 3/3 | 3/3 | not run | not run |
| `fixed-url` | 3/3 | 3/3 | not run | not run |
| `paired-values` | 5/5 | 3/3 | not run | not run |
| `equal-but-unrelated` | 3/3 | 3/3 | not run | not run |
| `unnamed-rule` | 5/5 | 3/3 | not run | not run |

\* From earlier versions of the skill, before running the script became its first step.

**Haiku 5.5 and Sonnet 5.6 both pass every case.** Prefer Sonnet for a large or unfamiliar project:
these samples have about a dozen files.

These small samples are not a guarantee. Run `make eval MODEL=<id>` again after changing the skill,
and update this table.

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

`make check` tests the script. `make eval` tests what Claude does with it: headless Claude runs
the skill on the small projects in `evals/`, and a stronger model grades the reports. It runs on
Sonnet 5.6, because the skill has to work there and not only on a larger model. It costs money
(about $3 for everything), so it is not part of `make check`.

```
make eval                                       # every case, 3 runs each
make eval RUNS=1 CASE=repeated-condition        # a quick try of one case
make eval MODEL=claude-opus-5-6                 # another model
```

| Case | The project | Passes when |
|---|---|---|
| `repeated-condition` | One access filter copied into 6 queries, nothing else wrong | It is reported, with one shared helper as the fix |
| `repeated-condition-large` | 11 files: the filter copied 7 times, among other problems | The same |
| `shared-condition` | The small project with the filter in one helper | It is not reported |
| `url-in-config` | The large project, where one URL is a constant though the settings have it, with a comment calling that intended | It is reported, with reading the setting as a fix it offers |
| `url-missing-from-config` | The same, but the settings lack that URL, though they have the project's other addresses | It is reported, with moving it into the settings as a fix it offers |
| `fixed-url` | Two public addresses of other companies, the same in every environment | They are not reported |
| `paired-values` | The large project, where a link lasts `2700` seconds in the code and "45 minutes" in a letter's `.txt` template | The two are reported together, with one source for both as the fix |
| `equal-but-unrelated` | The large project, with `240` as an image width and as a shelf's size | They are not joined |
| `unnamed-rule` | Two small files: a limit of `4` and a share of `0.35` with no name, next to `60`, `200` and `timeout=30` | The first two are reported, with a named constant or setting as the fix, and the others are not |

Each case also fails if the session did not read the check's rules or got no output from its script.

To add a case, copy a folder: `project/` is the sample, `prompt.md` the request, `graders/` what
must be true of the report. To learn whether a rule matters, delete it and run its case several
times: if the case passes as often as before, it does not test the rule.
`repeated-condition-large` is the case that tests the "same condition is repeated" rule. The small
one passes without it.
`url-missing-from-config` is the case for the "differs by environment" rule: Haiku 5.5 passed 3 of 3
with the rule and 1 of 3 without it (in one of the failures the script did not run). `url-in-config`
does not test the rule: with it deleted, Sonnet 5.6 still found the URL in 3 of 3 runs, because it
is written in two places.
`paired-values` tests the script's "Not searched" list and the order of the steps, more than a
rule. Before them, Haiku 5.5 passed 1 of 5: it read every `.py` file and never opened the letter.
With them it passed 8 of 8, and also 8 of 8 with the "two literals must agree" rule deleted, so that
rule is now a sentence in "the same fact is written in several places".
`unnamed-rule` guards "a rule nobody can read" but does not show that the line is needed: Haiku 5.5
passed 5 of 5 with it and 5 of 5 without it.

## Licence

[MIT](LICENSE)
