#!/bin/bash
# loop2.sh NAME R ALPHABET ROUNDS LIB
touch out/$1.txt; for i in $(seq $4); do o=$(python3 cert.py out/$1.txt $2 $3 out/$1.cert ${ZT:-10} | tail -1); echo "$i $o"; [ -s out/$1.cert.holes ] || break
sort -u -k3 out/$1.cert.holes > out/$1.h; python3 chain.py out/$1.h $5 ${BIGC:-5} | grep '^C' >> out/$1.txt; done
