# sh grow.sh LETTER ALPHABET LEN : rows for words with the new letter, then walk and fix until nothing is refused
x=$1; A=$2; L=$3
[ -s r_$x.rows ] || ./rows $L 7 $A $x > r_$x.rows 2> r_$x.log; cat r_$x.log; touch add_$x.rows
for r in $(seq 1 15); do
  ls *.rows >/dev/null
  Q0=16 REF=ref.txt ./walk $A $(cat have.list) r_$x.rows add_$x.rows 2>walk.err > walk.out || { echo walk failed; tail -3 walk.err; exit 1; }
  echo "$x round $r: $(cat walk.out)"
  if grep -q CLOSED walk.out && [ ! -s ref.txt ]; then echo "r_$x.rows add_$x.rows" >> have.list; exit 0; fi
  [ -s ref.txt ] || exit 1
  KMAX=30 Q0=16 ./fix $A add_$x.rows $(cat have.list) r_$x.rows < ref.txt 2>fix.err; tail -3 fix.err
done
exit 1
