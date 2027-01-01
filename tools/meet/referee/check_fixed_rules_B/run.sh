#!/bin/sh
# Reader B checks for notes/proofs/fixed_rules_B.md. One process, no build. Usage: ./run.sh
cd "$(dirname "$0")" || exit 1
export PYTHONDONTWRITEBYTECODE=1
set -e
python3 lemma1.py
python3 thmB.py 12
python3 thmC.py
python3 thmA.py
