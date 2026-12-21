#!/usr/bin/env bash
# Build from editable sources. Explicit --source-vf selects an existing export.
# Stabilize timestamps and hash-dependent ordering across clean checkouts.
export SOURCE_DATE_EPOCH="${SOURCE_DATE_EPOCH:-1797811200}"
export PYTHONHASHSEED=0
set -euo pipefail
cd "$(dirname "$0")/.."
python_bin="${PYTHON:-python3}"
if [[ -z "${PYTHON:-}" && -x .venv/bin/python ]]; then
  python_bin=.venv/bin/python
fi
"$python_bin" tools/build_distribution_fonts.py --googlefonts-only "$@"
