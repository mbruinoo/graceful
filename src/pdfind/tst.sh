#!/bin/bash
# tst.sh W TRIES: success rate of the beam on the tuning list out/tn
FIXW=$1 LOG=$2 timeout 100 ./beam 1000 < out/tn 2>out/tn.log >/dev/null; python3 tune.py out/tn.log; awk '/^T/{n[$3]++;s[$3]+=$5;S+=$5;N++}END{for(k in n)printf "%s: %d/%d  ",k,s[k],n[k];print "all",S,N}' out/tn.log
