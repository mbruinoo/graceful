#!/bin/bash
# loop.sh NAME R ALPHABET ROUNDS : z3 names holes, cones fills them, again.   needs out/NAME.txt from a first run of cones
for i in $(seq $4); do o=$(python3 cert.py out/$1.txt $2 $3 out/$1.cert ${ZT:-10} | tail -1); echo "$i $o"; [ -s out/$1.cert.holes ] || break
sort -u -k3 out/$1.cert.holes | head -60 > out/$1.h; BIG=5 HOLES=out/$1.h out/cones2 $2 4 3 17 ${L2:-4000} 0 $3 >> out/$1.txt; HOLES=out/$1.h WANT=1 PH=0.5 out/cones2 $2 4 3 17 ${L2:-4000} 0 $3 >> out/$1.txt 2>/dev/null; done
