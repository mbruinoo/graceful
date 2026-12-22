#!/bin/bash
# grow.sh MOVES LO HI STEP LEGS-RULE: number of lines of the class for some paths: v in the middle, at a third, next to the end
for n in $(seq $2 $4 $3); do for l in "$((n/2)) $((n-1-n/2))" "$((n/3)) $((n-1-n/3))" "$((n-3)) 2" "$((n-5)) 4"; do echo "$1 3000000 $l"; done; done | xargs -P 4 -d '\n' -I{} sh -c "ALL=1 timeout 40 out/spi {}" | awk '{print $1+$2+1, $1, $2, $4, $6}' | sort -n -k1,1 -k2,2 | awk '{if($1!=p){printf "\n%d:",$1;p=$1} printf "  (%d,%d) %s %d",$2,$3,$4,$5} END{print ""}'
