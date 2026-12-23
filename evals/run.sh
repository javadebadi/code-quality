#!/bin/bash
# Runs the tests in headless Claude. Use it through `make eval`, which sets the variables.
# The eval tool can't choose graders, so KIND and PROJECT run on a copy that has only what they need.
# DRAFT is a file with a new instruction: it is added to the rules in that copy.
set -euo pipefail
cd "$(dirname "$0")/.."
plugin=$PWD
name=${KIND:+-$KIND}${PROJECT:+-$PROJECT}${DRAFT:+-draft}
results=$PWD/evals/results/$(date +%Y-%m-%dT%H-%M-%S)$name

if [ -n "${DRAFT:-}" ] && [ ! -f "$DRAFT" ]; then
  echo "There is no file $DRAFT"
  exit 1
fi

if [ -n "$name" ]; then
  graders="${KIND:-*}-*.md"
  projects="*-${PROJECT:-*}"
  if [ -z "$(find evals -path "evals/$projects/graders/$graders")" ]; then
    echo "No graders for KIND=${KIND:-} PROJECT=${PROJECT:-}. There are:"
    ls evals/*/graders | sed -nE 's/^([a-z]+)-(found|left-alone)\.md$/  \1/p' | sort -u
    exit 1
  fi
  plugin=$(cd "$(mktemp -d)" && pwd -P)
  trap 'rm -rf "$plugin"' EXIT
  rsync -a --exclude results .claude-plugin skills evals "$plugin/"
  find "$plugin"/evals/*/graders -name '*.md' ! -name "$graders" ! -name ran-script.md -delete
  for case in "$plugin"/evals/*/; do
    # shellcheck disable=SC2053 # $projects is a pattern
    if [[ $(basename "$case") != $projects ]] || [ -z "$(find "$case/graders" -name "$graders" ! -name ran-script.md)" ]
    then rm -r "$case"; fi
  done
  if [ -n "${DRAFT:-}" ]; then cat "$DRAFT" >> "$plugin/skills/check/checks/hardcoded-literals.md"; fi
fi

claude plugin eval "$plugin" --scaffold --trust-plugin --ablation none --no-publish \
  --model "$MODEL" --judge-model "$JUDGE" --runs "$RUNS" --concurrency 5 --max-cost-usd 5 \
  --output-dir "$results" --allow-tools "Read(/$plugin/**)" 'Bash(uv run:*)' 'Bash(grep:*)' \
  'Bash(cat:*)' 'Bash(ls:*)' 'Bash(sed -n:*)' 'Bash(head:*)'
