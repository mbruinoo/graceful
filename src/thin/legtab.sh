#!/bin/bash
# legtab.sh: class A lines of a path with an inner dot on the end, legs a = 1, 2, .. and n-1-a
for n in ${*:-12 20 30}; do echo "$n: $(python3 -c "
n=$n; g=lambda k:'('*k+')'*k
for a in range(1,(n-1)//2+1): print('('+g(n-1-a)+g(a)+')')" > out/lt; ./fam32 < out/lt > out/lt.r; awk 'NR==FNR{c[$1]=$5;next}{printf "%s ",c[$1]}' out/lt.r out/lt)"; done
