#!/bin/sh
# sh notes/proofs/check_path_mean_B/run.sh          (about a minute, one thread; builds in a temporary folder)
# with the argument "five": also two strands of 5 places, a few minutes more
set -e
export PYTHONDONTWRITEBYTECODE=1
H=$(cd "$(dirname "$0")" && pwd); W=$(mktemp -d); trap 'rm -r "$W"' EXIT
python3 "$H/check.py"
g++ -O2 -o "$W/two" "$H/two_strands.cpp"
L="3:3 4:3 4:4 5:4"; [ "$1" = five ] && L="$L 5:5"
for ab in $L; do a=${ab%:*}; b=${ab#*:}
  python3 - "$H/check.py" $((a+b-2)) > "$W/f" <<'P'
import sys
src = open(sys.argv[1]).read().rsplit("\npart4();", 1)[0]; exec(src)
for E, t in typed_forests(int(sys.argv[2])): print(len(E), *t, *[z for e in E for z in e])
P
  "$W/two" $a $b < "$W/f"; done
