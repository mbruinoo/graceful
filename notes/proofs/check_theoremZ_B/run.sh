#!/bin/sh
# Reader B's check of Theorem Z. Python 3 only; one thread; about half a minute.
set -e
cd "$(dirname "$0")"
PYTHONDONTWRITEBYTECODE=1
export PYTHONDONTWRITEBYTECODE
python3 rows.py
python3 build.py 13 6000
python3 exception.py
python3 superdock.py
