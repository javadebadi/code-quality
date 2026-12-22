#!/bin/bash
# Prepares the empty folder a test session works in; called by each case's setup.sh.
# Runs the script once first: that downloads the linters, which the session's sandbox can't do.
set -euo pipefail
case_folder=$1
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
cp -R "$case_folder/project/." .
uv run --no-project "$here/../skills/check/scripts/find_literals.py" . > /dev/null
