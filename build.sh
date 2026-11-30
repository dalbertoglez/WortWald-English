#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 src/build71.py "$@"
cp WortWald_English_71_COMPACTO.html docs/index.html
