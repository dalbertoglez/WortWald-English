#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 src/build57.py
cp WortWald_English_57_COMPACTO.html docs/index.html
