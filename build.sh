#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 src/build63.py
cp WortWald_English_63_COMPACTO.html docs/index.html
