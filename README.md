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

## Install

```
claude plugin marketplace add javadebadi/code-quality
claude plugin install code-quality@code-quality-tools
```

Updates: `claude plugin update code-quality@code-quality-tools`, or turn on auto-update for the
marketplace in `/plugin` > Marketplaces. The plugin has no `version` on purpose: with one, new
commits would not reach anyone until it was raised.

To try it for one session without installing: `claude --plugin-dir ~/repos/code-quality`

## Add a check

1. Write `skills/check/checks/<name>.md`: how to find candidates, when to report, when to drop.
2. Add a row to the table in `skills/check/SKILL.md`.
3. If it needs a script, put it in `scripts/` with a test. Use an existing linter where there is one.

`make check` lints, tests and validates the plugin.

## Test the judging

`make check` tests the script. `make eval` tests what Claude does with it: headless Claude runs
the skill on the small projects in `evals/`, and a stronger model grades the reports. It runs on
Sonnet 5.6, because the skill has to work there and not only on a larger model. It costs money
(about $1 and two minutes for everything), so it is not part of `make check`.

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

Each case also fails if the session did not read the check's rules or got no output from its script.

To add a case, copy a folder: `project/` is the sample, `prompt.md` the request, `graders/` what
must be true of the report. To learn whether a rule matters, delete it and run its case several
times: if the case passes as often as before, it does not test the rule.
`repeated-condition-large` is the case that tests the "same condition is repeated" rule. The small
one passes without it.
