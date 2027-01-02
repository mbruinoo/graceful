#!/bin/sh
# Referee A, Theorem T.  About 12 minutes in all, one thread, under 1 GB.  Binaries go to a temporary folder.
set -e
here=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
g++ -O2 -shared -fPIC -o "$tmp/match.so" "$here/match.cpp"
g++ -O3 -o "$tmp/exact" "$here/exact.cpp"
export MATCH_SO="$tmp/match.so" PYTHONDONTWRITEBYTECODE=1 OUT="$tmp"
echo "== small cases, exact search";               "$tmp/exact"
echo "== every row of section 4, P odd";           python3 "$here/rows.py" 120
echo "== every row of section 4, P even";          BIGP=200002 python3 "$here/rows.py" 120
echo "== section 5 point 3: the exchange";         python3 "$here/parity_swap.py"
echo "== section 5 point 3: other numbers, mend";  python3 "$here/parity_mend.py"
echo "== section 5 point 3: with branches on the way"; python3 "$here/parity_branches.py"
echo "== section 5 point 4: free shift";           python3 "$here/shift_lemma.py"
echo "== whole trees, exact pile sizes";           python3 "$here/full.py" 0 200
echo "== further piles";                           python3 "$here/manypiles.py"
echo "== section 6 with four piles (author's three.py)"; python3 "$here/further_cost.py" 5000 420
echo "== lead: one rule at a top";                 python3 "$here/lead_one_rule.py"
rm -rf "$tmp"
