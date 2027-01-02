#!/bin/sh
# Usage: sh run.sh DIR   (DIR: a folder outside the repository for the binaries). One thread.
set -e
S=$(cd "$(dirname "$0")" && pwd); B=${1:?give a build folder}; mkdir -p "$B"
for p in enum cross families odd pds; do g++ -O3 -march=native -std=c++17 -o "$B/$p" "$S/$p.cpp"; done

# the counterexample to rule 2, by the two methods (seconds)
"$B/pds" 24 | grep -E "a= 6 b= 8|a= 8 b= 8|a=10 b=10"
python3 "$S/confirm.py" 2,4 3,3 4,4 6,8 8,8 10,10          # about a minute

# all small cases: enum to 14 nodes (about 2 min), second method to 12 (20 s)
"$B/enum" 14
"$B/cross" 12

# the family, every a <= b, to 40 nodes (about a minute)
"$B/pds" 40

# near stars
"$B/families" glue 26                                       # about 6 min
"$B/families" glue2 5 3 6 9 12                              # about 3 min
"$B/families" formula 40 3
"$B/families" pile 5 5 6 7 8 11 12 13 18
timeout 520 "$B/families" pile 7 6 7 8 9 10 11 12 13 14 || true
timeout 500 "$B/families" two 26 || true                    # the limit cuts it at 4 steps apart
"$B/odd" all 4 6 8 10 12 14 16                              # about 5 min
"$B/odd" all 18                                             # stops itself after 8 min; finds the case at 18
