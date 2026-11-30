#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 src/build65.py
cp WortWald_English_65_COMPACTO.html docs/index.html
