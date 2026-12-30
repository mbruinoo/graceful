#!/bin/sh
# Reader B's check of ../tips_B_29dec.md. g++ only. Exit 0: every tree right, every control refused.
cd "$(dirname "$0")"; D=${D:-$(mktemp -d)}; mkdir -p "$D"
sed -n '/^\/\/ -* piece labeller (own)/,/^\/\/ -* rough to real/p' ../check_long_arms_12_B/build.cpp > "$D/piece.h"
g++ -O2 -std=c++17 -I "$D" -o "$D/check" check.cpp || exit 1
C="$D/check"; fail=0
"$C" lemma || fail=1
"$C" lead || fail=1
"$C" tree 1 1 16 > "$D/h1" & P1=$!
"$C" tree 2 2 8 2 > "$D/h2" & P2=$!
"$C" tree top 3 12 > "$D/top" & P3=$!
"$C" tree 1 4 4 20 > "$D/h1w" & P4=$!
for p in $P1 $P2 $P3 $P4; do wait $p || fail=1; done
cat "$D/h1" "$D/h1w" "$D/h2" "$D/top"
for c in 1 2 3; do "$C" tree 1 5 4 3 $c || fail=1; done
"$C" tree top 6 4 3 1 || fail=1
echo "exit $fail"; exit $fail
