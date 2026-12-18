#!/bin/bash
# summ.sh OUTFILE : counts by vertex kind and status, mean/max time of builds
awk '{n=split($1,a,"_"); print a[n], $5}' $1 | sort | uniq -c | tr '\n' ';'; echo
awk '$5=="built"{s+=$6;c++; if($6>mx)mx=$6} END{if(c) printf "built %d mean %.2fs max %.2fs\n",c,s/c,mx}' $1
