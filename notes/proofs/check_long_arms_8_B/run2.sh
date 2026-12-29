#!/bin/sh
# Reader B's check of Theorem 2 (section 7). Run parts:  sh run2.sh rough | control | real1 | real2   (none = all).
# Each part a few minutes on 4 cores; real2 about ten. Sizes and counts are in the output lines.
cd "$(dirname "$0")"; D=${D:-/tmp/long_arms_8_B}; mkdir -p "$D"
ulimit -s unlimited
export ORACLE="$D/oracle"
[ -x "$ORACLE" ] || g++ -O3 -march=native -std=c++17 -pthread -o "$ORACLE" oracle.cpp || exit 1
part=${1:-all}
if [ $part = all ] || [ $part = rough ]; then for s in 1 2 3 4; do python3 check2.py rough 120 $s > "$D/r$s" & done; wait; cat "$D"/r[1-4]; fi
if [ $part = all ] || [ $part = control ]; then for k in equal near wide; do python3 check2.py control $k 40 1; done; fi
if [ $part = all ] || [ $part = real1 ]; then
  for s in 1 2 3; do python3 check2.py real 1 8 $s > "$D/s$s" & done
  python3 check2.py real 1 4 1 noD > "$D/s4" &          # control: colour counts ignored in the joining edges
  wait; cat "$D"/s[1-4]; fi
if [ $part = all ] || [ $part = real2 ]; then python3 check2.py real 2 1 2; fi
