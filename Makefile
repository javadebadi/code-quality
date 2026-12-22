.PHONY: check
check:
	uvx ruff@0.17.8 check --line-length 100 skills tests
	uv run --no-project --with pytest pytest -q tests
	claude plugin validate .

# Runs the skill in headless Claude on the sample projects in evals/. Costs money.
# RUNS=1 for a quick try, CASE=<name> for one case, MODEL=<id> for another model.
RUNS ?= 5
CASE ?= *
# The skill has to work on this model, the smallest, not only on a stronger one.
MODEL ?= claude-haiku-5-5
JUDGE ?= claude-sonnet-5-6
.PHONY: eval
eval:
	claude plugin eval . --scaffold --trust-plugin --ablation none --no-publish \
		--model $(MODEL) --judge-model $(JUDGE) --runs $(RUNS) --case '$(CASE)' --concurrency 3 --max-cost-usd 10 \
		--allow-tools 'Read(/$(CURDIR)/**)' 'Bash(uv run:*)' 'Bash(grep:*)' 'Bash(cat:*)' \
		'Bash(ls:*)' 'Bash(sed -n:*)' 'Bash(head:*)'
