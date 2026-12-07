#!/bin/bash
# scale.sh PMAX nmin nmax : every three-legged spider; per n, how many have NO route / hit the node limit
P=$1
for n in $(seq $2 $3); do
  for a in $(seq 1 $n); do for b in $(seq $a $n); do c=$((n-1-a-b)); [ $c -ge $b ] && echo "$a $b $c $P 300000"; done; done | xargs -P 4 -L 1 ./spiderdfs > /tmp/scale_$P.tmp
  echo "pieces<=$P n=$n: spiders $(wc -l < /tmp/scale_$P.tmp), NO $(grep -c ': NO' /tmp/scale_$P.tmp), LIMIT $(grep -c LIMIT /tmp/scale_$P.tmp):$(grep ': NO\|LIMIT' /tmp/scale_$P.tmp | sed 's/ n=.*: / /; s/  (.*//' | tr '\n' ';' | cut -c1-300)"
done
