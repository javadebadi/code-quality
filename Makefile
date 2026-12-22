.PHONY: check
check:
	uvx ruff@0.17.8 check --line-length 100 scripts tests
	uv run --no-project --with pytest pytest -q tests
	claude plugin validate --strict .
