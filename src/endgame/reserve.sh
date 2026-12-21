#!/bin/bash
# reserve.sh CLASS N... : the reserve tests of WRITEUP section 5 on all trees of each size (labelled lines, no
# automorphism reduction).  Per tree: P_fail = vertices on no end slot of any buildable line; port_fail = vertices with
# no T2 slot in any buildable line; Q2_fail = ordered pairs (w,v) with no buildable line where v has a T2 slot and,
# after a leaf on v there, w has one.
cd "$(dirname "$0")"; mkdir -p out; C=$1; shift
for N in "$@"; do python3 ../gentrees.py $N | awk '{s=""; for(i=1;i<=NF;i+=2) s=s $i "-" $(i+1) " "; print s}' > out/trees$N.txt
  ./eg $C --reserve2 < out/trees$N.txt > out/reserve_${C}_$N.txt
  awk -v N=$N -v C=$C '{p+=($8>0); t+=($12>0); q+=($14>0)} END{print "class " C ", n=" N ": " NR " trees; end slot fails " p ", port fails " t ", Q2 fails " q}' out/reserve_${C}_$N.txt
done
