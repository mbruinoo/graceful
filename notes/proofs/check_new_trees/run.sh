#!/bin/sh
# sh run.sh [DIR for binaries]: the whole check, 4 processes at a time, about 2 minutes. Needs g++ and python3.
cd "$(dirname "$0")" || exit 1; D=${1:-$(mktemp -d)}; mkdir -p "$D"
for f in find common two_stars; do g++ -O2 -std=c++17 -o "$D/$f" $f.cpp || exit 1; done
export FIND="$D/find" D
printf '%s\n' "python3 check.py words 21 0 2" "python3 check.py words 21 1 2" "python3 check.py words 20 0 1" "python3 check.py words 19 0 1" \
  "python3 check.py one" "python3 check.py ends" "python3 check.py damage" "python3 check.py middle 1" "python3 check.py middle 2" "python3 check.py rows 1" \
  "python3 check.py rows 2" "python3 check.py double" "python3 check.py bridge 1" "python3 check.py bridge 2" "$D/common cat 15 20" "$D/common lob 19 22" "$D/two_stars 5 32" |
  xargs -P 4 -I{} sh -c '{} > "$D/$(echo "{}" | tr -c "a-z0-9\n" _ | tail -c 40).log" 2>&1 || echo "FAILED: {}"'
cat "$D"/*.log
