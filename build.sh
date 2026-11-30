#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 src/build69.py "$@"
cp WortWald_English_69_COMPACTO.html docs/index.html
