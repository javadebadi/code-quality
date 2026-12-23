.PHONY: check
check:
	uvx ruff@0.17.8 check --line-length 100 skills tests
	uv run --no-project --with pytest pytest -q tests
	claude plugin validate .

# Runs the skill in headless Claude on the sample projects in evals/. Costs money.
# KIND=number tests one kind of literal, PROJECT=shop one sample project, RUNS=1 is a quick try, MODEL=<id> is another model.
# DRAFT=<file> adds an instruction that is not in the rules yet, to compare with and without it.
KIND ?=
PROJECT ?=
DRAFT ?=
RUNS ?= 5
# The skill has to work on this model, the smallest, not only on a stronger one.
MODEL ?= claude-haiku-5-5
# Much cheaper than Sonnet, but it sometimes fails a good report: read the report before acting on a fail.
JUDGE ?= claude-haiku-5-5
.PHONY: eval
eval:
	@KIND='$(KIND)' PROJECT='$(PROJECT)' DRAFT='$(DRAFT)' RUNS='$(RUNS)' MODEL='$(MODEL)' JUDGE='$(JUDGE)' evals/run.sh
