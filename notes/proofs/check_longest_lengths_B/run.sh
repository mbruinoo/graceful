#!/bin/sh
# Reader B's check; one thread, needs python3 with networkx.  Writes nothing here.
cd "$(dirname "$0")" || exit 1
PYTHONDONTWRITEBYTECODE=1 python3 check.py
