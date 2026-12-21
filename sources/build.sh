#!/usr/bin/env bash
# Build only the Google Fonts pair. Keep native and public files untouched.
set -euo pipefail
cd "$(dirname "$0")/.."
python_bin="${PYTHON:-python3}"
if [[ -z "${PYTHON:-}" && -x .venv/bin/python ]]; then
  python_bin=.venv/bin/python
fi
"$python_bin" tools/build_distribution_fonts.py --googlefonts-only "$@"
