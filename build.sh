#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 src/build56.py
cp WortWald_English_56_COMPACTO.html docs/index.html
