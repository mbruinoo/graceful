#!/bin/sh
# Referee A checks of Theorem N. One thread, about 5.5 minutes. Nothing is written here.
set -e
cd "$(dirname "$0")"
T=$(mktemp -d)
echo "== section 5 end to end"; python3 sec5.py
echo "== sections 3 and 4"; python3 low.py
echo "== own lead: which nodes carry 0"; g++ -O2 -o "$T/zero" zero.cpp; "$T/zero" > "$T/zero.out"; python3 classify.py "$T/zero.out"
rm -rf "$T"
