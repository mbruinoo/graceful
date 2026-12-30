#!/bin/sh
# Reader B's checks for ../three_legs_B_30dec.md. One thread, well under 10 minutes. Exit 0 = all passed.
cd "$(dirname "$0")" || exit 1
set -e
d=$(mktemp -d)
g++ -O2 -o "$d/t_path" t_path.cpp
g++ -O2 -o "$d/t_thm" t_thm.cpp
"$d/t_path"
"$d/t_thm" 150
rm -rf "$d"
echo ALL PASSED
