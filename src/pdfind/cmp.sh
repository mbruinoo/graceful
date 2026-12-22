#!/bin/bash
# cmp.sh BIN W TRIES LIST: successes and time
s=$(date +%s%N); WID=${WID:-4} FIXW=$2 LOG=$3 timeout 100 $1 1000 < $4 2>out/cmp.log >/dev/null; e=$((($(date +%s%N)-s)/1000000)); awk -v e=$e '/^T/{n++;if($5==0){f++;t[$2]=1}}END{c=0;for(k in t)c++;print n,"tries",f+0,"found",c,"trees",e/1000"s"}' out/cmp.log
