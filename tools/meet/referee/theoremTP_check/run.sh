#!/bin/sh
# Referee A's checks for notes/zero_two_piles.md (Theorem TP). One thread, about 45 minutes in all, each line under 9 minutes.
# Needs python3, networkx, g++. No binary is written into the repository.
set -e; cd "$(dirname "$0")"; B=$(mktemp -d)
# the list of section 6 carried out, every leaf written down and tested from the edges
for n in 3 4 5 6 7 8; do python3 -B main.py all $n; done
python3 -B gen.py ef 300 1 40000        # z bare, v further out
python3 -B gen.py k0 500 2 20000        # F6 with no pile in W
python3 -B gen.py far 300 3 6000        # long ways and arms
python3 -B gen.py s4 1500 4 4000        # P odd
python3 -B gen.py case2 400 5 5000      # section 4, case 2
python3 -B again.py s4 1500 4 4000 far 300 3 6000      # what did not come out above, with larger piles
python3 -B again.py case2 400 5 5000
python3 -B again.py k0 500 2 20000 ef 300 1 40000
python3 -B targeted.py                  # C3: one bare arm; pushed child with a left-over
python3 -B f5.py                        # row F5
python3 -B f6.py                        # the last sub-case of F6 does not occur
# exact search, independent of the page
g++ -O2 -o "$B/exact" exact.cpp
for a in "3 10" "4 10" "5 8" "6 7" "7 6"; do python3 -B exact.py "$B/exact" $a; done
# the lead: row A1 by the class row A2
python3 -B lead.py; python3 -B lead2.py
rm -rf "$B"
