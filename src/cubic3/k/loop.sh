# walk, widen every refused beginning, fix what is left
# in a folder holding walk, widen, fix (this folder and ..), base.rows (S10 small table + `rows 4 9 eabcdfghijk k`), add.rows
t0=$(date +%s)
for r in $(seq 1 100000); do Q0=16 MAXREF=20000 REF=ref.txt ./walk eabcdfghijk base.rows add.rows > walk.out 2>/dev/null; n=$(wc -l < ref.txt); [ $n -eq 0 ] && break
  Q0=16 TH=${TH:-6} timeout 300 ./widen eabcdfghijk add.rows base.rows < ref.txt 2>widen.err
  grep -q "widen: 0 rows" widen.err && { KMAX=30 Q0=16 timeout 400 ./fix eabcdfghijk add.rows base.rows < ref.txt 2>fix.err; grep -E "NONE|undecided" fix.err >> und.txt; }
  echo "r$r ref $n rows $(wc -l < add.rows) t $(($(date +%s)-t0)) $(cat walk.out)"; [ $(($(date +%s)-t0)) -gt ${BUD:-540} ] && break
done
echo "END r$r ref $n rows $(wc -l < add.rows) $(cat walk.out)"
