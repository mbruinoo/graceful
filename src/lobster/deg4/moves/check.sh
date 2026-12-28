# sh check.sh DIR : the claim of RESETS4.md section 8, from the stored rows alone (no search).  About 5 min on 4 cores.
set -e
D=$1; mkdir -p "$D"; here=$(cd "$(dirname "$0")" && pwd); S="$here/../../../../tools/scratch/scratch.py"
[ -f "$D/rows.txt" ] || { python3 "$S" get deg4/alpha_rows_27dec.txt.xz "$D/rows.xz"; xz -dc "$D/rows.xz" > "$D/rows.txt"; }
[ -f "$D/moves.txt" ] || { python3 "$S" get deg4/moves_rows_28dec.txt.xz "$D/moves.xz"; xz -dc "$D/moves.xz" > "$D/moves.txt"; }
g++ -O3 -march=native -o "$D/stuck" "$here/../resets/stuck.cpp"
for p in 0 1 2; do "$D/stuck" $p 012345 20 3000000 "$D/open_$p.txt" "$D/rows.txt" "$D/moves.txt"; done       # words still open, by length
for i in 0 1 2 3; do python3 -I "$here/../check_rows.py" "$D/moves.txt" $i 4 > "$D/chk$i.log" & done; wait; cat "$D"/chk?.log   # every new row, from the definition
