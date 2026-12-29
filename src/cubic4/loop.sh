# sh lp.sh LETTERS BASE ADD : walk, fix, widen until nothing is refused
A=$1; B=$2; X=$3; [ -f $X ] || : > $X; t0=$(date +%s); : > prev
for r in $(seq 1 2000); do Q0=16 MAXREF=3000 REF=rl.txt ./walk4 $A $B $X > wl.out 2>/dev/null; n=$(wc -l < rl.txt); [ $n -eq 0 ] && { echo "CLOSED r $r extra $(wc -l < $X) t $(($(date +%s)-t0)) $(cat wl.out)"; exit 0; }
  KMAX=30 Q0=16 ./fix4 $A $X $B < rl.txt 2>fl.err; grep -E "NONE|undecided" fl.err >> und.txt
  if grep -q "fix: 0 blocks, 0 whole" fl.err || cmp -s rl.txt prev; then BAD= Q0=16 QW=16 TH=8 LMAX=16 ./widen4 $A $X $B < rl.txt 2>/dev/null; fi; cp rl.txt prev
  [ $((r%20)) -eq 0 ] && echo "r $r ref $n extra $(wc -l < $X) t $(($(date +%s)-t0)) $(sed 's/.*followed/f/;s/,.*//' wl.out)"
  [ $(($(date +%s)-t0)) -gt ${BUD:-500} ] && break
done; echo "r $r not closed ref $n extra $(wc -l < $X) $(cat wl.out)"
