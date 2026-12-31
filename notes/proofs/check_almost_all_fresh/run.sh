#!/bin/sh
# fresh reader's checks. usage: run.sh "4 270004 1e-5" "5 810011 1e-5" "4 1350007 1e-6"  (K N eta; 12, 85, 51 s on 4 threads)
cd "$(dirname "$0")";T=$(mktemp -d);python3 table_fresh.py
python3 -c "
import json
d=json.load(open('../../../src/blurred/almost_law.json'));Q=d['Q']
for e in d['sol']:
  if e[0]=='psi':print(e[1],'p',e[2],repr(e[3]/Q))
  elif isinstance(e[1],str):print(e[0],'f',e[1][1],e[2],repr(e[3]/Q))
  else:print(*e[:4],repr(e[4]/Q))">$T/t
g++ -O3 -march=native -fopenmp -o $T/law law_fresh.cpp || exit 1
for a in "$@";do timeout 170 env OMP_NUM_THREADS=4 $T/law $a <$T/t;done
for a in "2 3100 1" "2 4001 2" "3 9501 3" "3 20000 4";do echo "== finish $a";python3 finish_fresh.py $a;done
