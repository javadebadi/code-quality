#!/bin/bash
# The project is the one from repeated-condition-large, with this case's files put over it.
set -euo pipefail
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
cp -R "$here/../repeated-condition-large/project/." .
bash "$here/../prepare.sh" "$here"
