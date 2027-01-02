#!/bin/sh
# Referee A's own checks of notes/zero_anywhere.md. Plain Python 3 and g++, one thread, about 12 minutes.
# None of these programs uses src/glue/zero_large/.
cd "$(dirname "$0")" || exit 1
export PYTHONDONTWRITEBYTECODE=1
python3 rowcheck.py                 # the 82 rows of section 7, every class of N mod 48, exact
python3 kernels.py 13               # Lemma 1 and the list of Lemma 2, every tree to 13 nodes off the pile
python3 exhaust.py 12 12000         # the theorem run as a program from the text: all trees to 12, then random ones
python3 crosscheck.py               # the checker itself against a full listing of the pile, N about 200,000
T=$(mktemp -d)
g++ -O2 -w -o "$T/exact" exact.cpp  # exact search that knows nothing of the note
python3 exact_feed.py 9 17 18 19 20 | "$T/exact" | tail -1
python3 exact_feed.py 10 19 22 2>/dev/null | timeout 260 "$T/exact" | tail -1   # partial: stops on time
rm -rf "$T"
