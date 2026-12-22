#!/bin/bash
# The project is the one from url-in-config, with this case's files put over it.
set -euo pipefail
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
cp -R "$here/../repeated-condition-large/project/." .
cp -R "$here/../url-in-config/project/." .
bash "$here/../prepare.sh" "$here"
