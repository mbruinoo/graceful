#!/bin/sh
# Reader B's checks for blurred_B_31dec.md. About 5 minutes, one thread, Python 3 only.
set -e
cd "$(dirname "$0")"
python3 layout.py
python3 step.py
python3 constants.py
python3 controls.py
echo ALL CHECKS DONE
