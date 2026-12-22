#!/bin/bash
# The spine theorem from the committed table, one command.  usage: replay.sh [controls]
# Checks the checksum, unpacks to a temporary folder, runs two checkers that share no code (replay.py: standalone; check.py), and ends with
# "SPINE THEOREM REPLAYED" and exit status 0 only if all of it passed.  Needs python3, xz, sha256sum.  Expected counts: table/README.md.
# controls: six spoiled copies of the table; each must be refused.
set -euo pipefail; cd "$(dirname "$0")"; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
(cd table; sha256sum -c spine_table.xz.sha256); xz -dc table/spine_table.xz > "$T/t"
if [ "${1:-}" = controls ]; then
 k=0; P=()
 bad(){ k=$((k+1)); mv "$T/b" "$T/b$k"; one "$1" "$T/b$k" & P+=($!); }
 one(){ if python3 replay.py "$2" 4 0 > "$2.o"; then echo "NOT REFUSED: $1"; return 1; fi; grep -q '^FAILED' "$2.o" || { echo "crashed: $1"; return 1; }; echo "refused: $1 -- $(tail -1 "$2.o" | cut -c1-150)"; }
 grep -v '^C ' "$T/t" > "$T/b"; bad "no last pieces"
 awk '!/^[RC] /||split($2,a,",")<8' "$T/t" > "$T/b"; bad "no pieces of 8 or more spine nodes"
 awk '!/^[RC] /||$2!~/(^|,)7$/' "$T/t" > "$T/b"; bad "no piece ending in the hub with three leaves"
 awk '/^R /&&NF>12&&!d{x=$6;$6=$9;$9=x;d=1}1' "$T/t" > "$T/b"; bad "two slots of one ring exchanged"
 awk '/^R /&&!d{$4=$4+1;d=1}1' "$T/t" > "$T/b"; bad "one depth wrong"
 sed '1s/ [^ ]*$//' "$T/t" | awk '!/^[RC] /||$2!~/7/' > "$T/b"; bad "one of the 8 branches left out"
 for p in "${P[@]}"; do wait $p; done
 echo "ALL CONTROLS REFUSED"; exit 0; fi
python3 replay.py "$T/t" & a=$!                       # the checks run side by side; each must end with status 0
python3 check.py replay "$T/t" > "$T/o1" 2>&1 & b=$!
python3 check.py grow "$T/t" 60 300 1 > "$T/o2" 2>&1 & c=$!
ok=1; wait $a || ok=0; wait $b || ok=0; wait $c || ok=0
echo "--- second checker, check.py: replay, then whole trees"; cat "$T/o1" "$T/o2"
[ $ok = 1 ] || { echo "REPLAY FAILED"; exit 1; }
echo "SPINE THEOREM REPLAYED"
