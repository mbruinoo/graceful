#!/bin/sh
# runbig.sh SIZE COUNT CAP STARTS MODES... : rough success rates of bigsearch per family (gen.py seed 7+SIZE)
SIZE=$1; COUNT=$2; CAP=$3; STARTS=$4; shift 4
for K in random spider lobster tab caterpillar; do
  python3 gen.py $K $SIZE $COUNT $((7+SIZE)) > /tmp/pr_$K$SIZE.txt
  for M in "$@"; do
    ./bigsearch $M $CAP $STARTS 1 < /tmp/pr_$K$SIZE.txt | awk -v k=$K -v m=$M -v s=$SIZE '{f+=$4; if($4) nm+=$10} END{printf "size %d %-11s mode %s found %d of %d  mean N moves on found chains %.2f\n",s,k,m,f,NR,(f?nm/f:0)}'
  done
done
