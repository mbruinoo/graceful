#!/bin/bash
# hubfam.sh KMAX SEC PATTERN... : exact, A = k leaves; prints the k with no line. y marked []
KM=$1; S=$2; shift 2
for f in "$@"; do for k in $(seq 1 $KM); do a=$(printf '()%.0s' $(seq 1 $k)); echo "${f//A/$a}"; done; done > out/hf.$$
cd ../w3; python3 yex.py $S < ../join/out/hf.$$ > ../join/out/hr.$$; cd ../join
python3 - "$KM" out/hr.$$ "$@" <<'P'
import sys
K=int(sys.argv[1]); R=[l.split() for l in open(sys.argv[2])]
for i,f in enumerate(sys.argv[3:]):
    r=R[i*K:(i+1)*K]; print(f.ljust(34),'zeros at k =',[k+1 for k in range(K) if r[k][2]=='ZERO'],'open',[k+1 for k in range(K) if r[k][2]=='?'])
P
