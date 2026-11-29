#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 src/build62.py
cp WortWald_English_62_COMPACTO.html docs/index.html
