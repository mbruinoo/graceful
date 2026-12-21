#!/bin/bash
# ex.sh CLASS RULE N1 N2 ...: exhaustive chain search for every tree; prints the counts and the first failing trees; stops at a failure
cd "$(dirname "$0")"; C=$1; R=$2; shift 2
for n in "$@"; do rm -f out/tmp_$$_*; split -n r/4 out/trees$n.txt out/tmp_$$_
  for f in out/tmp_$$_??; do ./wy $C --exhaust --cap 600 --rule "$R" < $f > $f.res & done; wait
  s=$(cat out/tmp_$$_*.res | awk '{c[$6]++} END{for(k in c) printf "%s:%d ",k,c[k]}'); echo "$C $R n=$n $s"
  bad=0; for f in out/tmp_$$_??; do for i in $(awk '$6!="FOUND"{print $2}' $f.res | tr -d t | head -2); do echo "   fails: $(sed -n "$((i+1))p" $f)"; bad=1; done; done
  rm -f out/tmp_$$_*; [ $bad = 1 ] && break; done
