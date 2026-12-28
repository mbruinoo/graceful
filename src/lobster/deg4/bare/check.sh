# sh check.sh DIR : the middle of RESETS4.md, from stored rows alone (no search).  About 5 min on 4 cores, 8 GB.
set -e
D=$1; mkdir -p "$D"; here=$(cd "$(dirname "$0")" && pwd); S="$here/../../../../tools/scratch/scratch.py"
[ -f "$D/rows.txt" ] || { python3 "$S" get deg4/alpha_rows_27dec.txt.xz "$D/rows.xz"; xz -dc "$D/rows.xz" > "$D/rows.txt"; }
[ -f "$D/bare.txt" ] || { python3 "$S" get deg4/bare_rows_28dec.txt.xz "$D/bare.xz"; xz -dc "$D/bare.xz" > "$D/bare.txt"; }
g++ -O3 -march=native -o "$D/walk" "$here/walk.cpp"
for p in 0 1 2; do "$D/walk" $p 0 24 "$D/end$p.txt" "$D/rows.txt" "$D/bare.txt"; done   # open words into {0,1,2}: at the end only the nine starts + bare
"$D/walk" 5 4 24 "$D/end5.txt" "$D/rows.txt" "$D/bare.txt"                              # (B2): none left
python3 -I "$here/b1.py" "$here/starts.txt" "$D/bare.txt"                                # (B1)
for i in 0 1 2 3; do python3 -I "$here/../check_rows.py" "$D/bare.txt" $i 4 > "$D/chk$i.log" & done; wait; cat "$D"/chk?.log
