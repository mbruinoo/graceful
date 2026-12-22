#!/bin/bash
# loop4.sh NAME R ALPHABET ROUNDS SECS : certificate, then the constraint solver on its holes
for i in $(seq $4); do echo "$i $(python3 cert.py out/$1.txt $2 $3 out/$1.cert ${ZT:-15} | tail -1)"; [ -s out/$1.cert.holes ] || break
sort -u -k3 out/$1.cert.holes | head -${NHO:-12} > out/$1.h4; python3 capsat.py out/$1.h4 $5 2> out/$1.e4 | grep '^C' >> out/$1.txt; tail -1 out/$1.e4; done
