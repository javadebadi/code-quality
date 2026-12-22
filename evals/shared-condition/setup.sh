#!/bin/bash
# Puts the sample project in the empty folder the test session works in.
set -euo pipefail
cp -R "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/project/." .
