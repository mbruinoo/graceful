#!/bin/bash
# opens.sh file n secs : the demands left open by jn at n nodes, searched longer
awk -v n=$2 '$1=="OPEN"&&$2==n{a=$6==4?-1:$6;b=$7==4?-1:$7;print "D",$3,$4,$5,a,b}' $1 > out/o$2.in; out/hard $3 300 < out/o$2.in > out/oh$2.txt; echo "n=$2 $(tail -1 out/oh$2.txt)"; grep ^OPEN out/oh$2.txt
