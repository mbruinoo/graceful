#!/bin/bash
# sweep.sh CLASS RULE N [CAP=5]: chain rule on all trees with N dots, 4 processes; failures to out/sw_*.txt, summary to stdout
cd "$(dirname "$0")"; T=out/sw_$1_${2//\//,}_$3; split -n r/4 out/trees$3.txt $T.p; for f in $T.p??; do ./chain $1 $2 ${4:-5} < $f > $f.o & done; wait
cat $T.p??.o | grep -E '^(NONE|UNDEC)' > $T.txt; cat $T.p??.o | grep ^class | awk -v n=$3 '{for(i=1;i<=NF;i++){if($i=="trees")t+=$(i+1);if($i=="chain")c+=$(i+1);if($i=="NONE")x+=$(i+1);if($i=="UNDEC")u+=$(i+1)}} END{print $1,$2,$3,$4,"n",n,"trees",t,"chain",c,"NONE",x,"UNDEC",u}'; head -${SHOW:-1} $T.txt; rm $T.p*
