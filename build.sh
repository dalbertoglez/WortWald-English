#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 src/build55.py
cp WortWald_English_55_COMPACTO.html docs/index.html
