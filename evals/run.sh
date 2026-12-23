#!/bin/bash
# Runs the test in headless Claude. Use it through `make eval`, which sets the variables.
# The eval tool can't choose graders, so KIND runs on a copy that has only the graders of that kind.
set -euo pipefail
cd "$(dirname "$0")/.."
plugin=$PWD
results=$PWD/evals/results/$(date +%Y-%m-%dT%H-%M-%S)${KIND:+-$KIND}

if [ -n "${KIND:-}" ]; then
  if ! ls evals/*/graders/"$KIND"-*.md > /dev/null 2>&1; then
    echo "No graders for KIND=$KIND. There are:"
    ls evals/*/graders | sed -nE 's/^([a-z]+)-(found|left-alone)\.md$/  \1/p' | sort -u
    exit 1
  fi
  plugin=$(cd "$(mktemp -d)" && pwd -P)
  trap 'rm -rf "$plugin"' EXIT
  rsync -a --exclude results .claude-plugin skills evals "$plugin/"
  find "$plugin"/evals/*/graders -name '*.md' ! -name "$KIND-*" ! -name ran-script.md -delete
fi

claude plugin eval "$plugin" --scaffold --trust-plugin --ablation none --no-publish \
  --model "$MODEL" --judge-model "$JUDGE" --runs "$RUNS" --concurrency 5 --max-cost-usd 5 \
  --output-dir "$results" --allow-tools "Read(/$plugin/**)" 'Bash(uv run:*)' 'Bash(grep:*)' \
  'Bash(cat:*)' 'Bash(ls:*)' 'Bash(sed -n:*)' 'Bash(head:*)'
