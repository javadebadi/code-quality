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
2026-12-22, for the skill as of commit `340b7a2`, graded by Opus 5.6:

| Model | `repeated-condition` | `repeated-condition-large` | `shared-condition` | Cost of the 9 runs | Verdict |
|---|---|---|---|---|---|
| Sonnet 5.6 | 3/3 | 3/3 | 3/3 | $1.07 | **Works, recommended** |
| Opus 5.6 | 3/3 | 3/3 | 3/3 | $1.74 | **Works** |
| Haiku 5.5 | 0/3 | 0/3 | 1/3, not a real pass | $0.17 | **Does not work yet** |

Haiku stopped after a command was refused and never checked the code, so this does not show whether
it could find the problems. Its one pass is a gap in the tests: an empty report reports nothing
wrong, and `ran-script` was satisfied by the script's source code.

Three small samples are not a guarantee. Run `make eval MODEL=<id>` again after changing the skill,
and update this table.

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
3. If it needs a script, put it in `skills/check/scripts/` with a test, and its command in
   `SKILL.md`, in the text and in `allowed-tools`. Use an existing linter where there is one.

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
| `url-in-config` | The large project, where one URL is a constant though the settings have it, with a comment calling that intended | It is reported, with reading the setting as a fix it offers |
| `url-missing-from-config` | The same, but the settings lack that URL, though they have the project's other addresses | It is reported, with moving it into the settings as a fix it offers |
| `fixed-url` | Two public addresses of other companies, the same in every environment | They are not reported |

Each case also fails if the session did not read the check's rules or got no output from its script.

To add a case, copy a folder: `project/` is the sample, `prompt.md` the request, `graders/` what
must be true of the report. To learn whether a rule matters, delete it and run its case several
times: if the case passes as often as before, it does not test the rule.
`repeated-condition-large` is the case that tests the "same condition is repeated" rule. The small
one passes without it.
`url-missing-from-config` is meant to test the "differs by environment" rule; it has not been run
yet. `url-in-config` does not test it: with the rule deleted, Sonnet 5.6 still found the URL in 3 of
3 runs, because it is written in two places.
