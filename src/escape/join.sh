#!/bin/sh
# join.sh t b : first line k of the certificate that a tower from the edge reaches -> base/bN.txt
n=$((2*($(wc -l < cert/t$1.txt)-2))); k=${3:-0}
while [ $k -lt $n ]; do timeout 20 out/down 3 1 "$(python3 base.py cert/t$1.txt $2 $k)" > out/bb$2; if grep -q TOWER out/bb$2; then cp out/bb$2 base/b$2.txt; echo "b=$2 t=$1 line $k: $(head -1 base/b$2.txt) $(python3 base.py check $2 < base/b$2.txt 2>&1|tail -1)"; exit 0; fi; k=$((k+1)); done; echo "b=$2 none"
