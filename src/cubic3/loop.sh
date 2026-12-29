# sh loop.sh BIN DIR LETTERS : BIN holds the programs, DIR rows.txt; refused words get new rows until none is left.
B=$1; cd "$2" || exit 1; A=$3; touch add.rows
for r in $(seq 1 20); do
  REF=ref.txt "$B/walk" $A rows.txt add.rows 2>walk.err > walk.out || { echo walk failed; tail -3 walk.err; break; }; echo "round $r: $(cat walk.out)"
  [ -s ref.txt ] || break
  "$B/fix" $A add.rows rows.txt < ref.txt 2> fix.err; tail -3 fix.err
done
