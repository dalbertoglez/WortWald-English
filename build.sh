#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 src/build61.py
cp WortWald_English_61_COMPACTO.html docs/index.html
