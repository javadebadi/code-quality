#!/bin/bash
# Copies the project into the empty folder a test session works in.
# Runs the script once first: that downloads the linters, which the session's sandbox can't do.
set -euo pipefail
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
cp -R "$here/project/." .
uv run --no-project "$here/../../skills/check/scripts/find_literals.py" . > /dev/null
