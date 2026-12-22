#!/bin/bash
# loop3.sh NAME R ALPHABET ROUNDS LIB : z3 names holes; chains, then the cap rule, then plain random search fill them
touch out/$1.txt; for i in $(seq $4); do o=$(python3 cert.py out/$1.txt $2 $3 out/$1.cert ${ZT:-10} | tail -1); echo "$i $o"; [ -s out/$1.cert.holes ] || break
sort -u -k3 out/$1.cert.holes | shuf -n ${NHO:-60} > out/$1.h; python3 chain.py out/$1.h $5 ${BIGC:-5} | grep '^C' >> out/$1.txt
python3 capfill.py out/$1.h $2 ${PH:-1} ${N2:-30} | grep '^C' >> out/$1.txt
[ -n "$PLAIN" ] && BIG=5 HOLES=out/$1.h WANT=1 PH=$PLAIN out/cones2 $2 4 3 17 4000 0 $3 | grep '^C' >> out/$1.txt; done
