# sh run.sh DIR : the numbers of RESETS4.md, "the endings", from the stored rows of the middle.  About 20 min on 4 cores.
set -e
D=$1; mkdir -p "$D"; here=$(cd "$(dirname "$0")" && pwd); S="$here/../../../../tools/scratch/scratch.py"
[ -f "$D/rows.txt" ] || { python3 "$S" get deg4/alpha_rows_27dec.txt.xz "$D/rows.xz"; xz -dc "$D/rows.xz" > "$D/rows.txt"; }
[ -f "$D/bare.txt" ] || { python3 "$S" get deg4/bare_rows_28dec.txt.xz "$D/bare.xz"; xz -dc "$D/bare.xz" > "$D/bare.txt"; }
(cd "$here/../moves" && python3 gen.py)
g++ -O3 -march=native -pthread -o "$D/ask" "$here/../bare/ask.cpp"; g++ -O3 -march=native -pthread -o "$D/loop" "$here/loop.cpp"
g++ -O3 -march=native -o "$D/walk" "$here/../bare/walk.cpp"; rm "$here/../moves/se128.h"; cd "$D"
rests() { for p in 0 1 2; do ./walk $p 0 24 r$p.txt rows.txt bare.txt $@; done; ./walk 5 4 24 r5.txt rows.txt bare.txt $@; cat r0.txt r1.txt r2.txt r5.txt; }
echo "== rests with no finish in the table"; rests > rests.log; grep "with no finish" rests.log
awk '{print $2, $1, -1}' r0.txt r1.txt r2.txt r5.txt > end.ask; ./ask < end.ask > end.rows 2> end.err; echo "found $(wc -l < end.rows)"; awk '{print $1}' end.err | sort | uniq -c
rests end.rows > rests.log; cat r0.txt r1.txt r2.txt r5.txt > nf0.txt; wc -l nf0.txt
echo "== first round with the listed stretches"; COUNT=1 ./loop nf0.txt nf0.txt c.txt rows.txt bare.txt end.rows
echo "== extra places for every listed stretch"; DUMP=dem.txt ./loop nf0.txt nf0.txt c.txt rows.txt bare.txt end.rows
: > exits.rows; : > exits.err; split -l 40000 dem.txt part.; for f in part.*; do TRIES=100 ./ask < $f >> exits.rows 2>> exits.err; done; rm part.*; wc -l dem.txt exits.rows
cat end.rows exits.rows > add.rows; echo "== first round again, and a sample of the failing words"; COUNT=1 SAMPLE=8000 ./loop nf0.txt nf0.txt sample.txt rows.txt bare.txt add.rows
awk '{print $2, $1, -1}' sample.txt > s.ask; TRIES=300 ./ask < s.ask > s.rows 2> s.err; echo "sample $(wc -l < s.ask): one block found $(wc -l < s.rows)"; awk '{print $1}' s.err | sort | uniq -c
python3 -I "$here/../check_rows.py" s.rows
