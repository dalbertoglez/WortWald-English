#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 src/build53.py
cp WortWald_English_53_COMPACTO.html docs/index.html
