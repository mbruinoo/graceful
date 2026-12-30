#!/bin/sh
# Reader B's check of ../long_arms_15_B_29dec.md.   sh run.sh   (exit 0 = all passed; 4 cores, about half an hour)
cd "$(dirname "$0")"; D=${1:-/tmp/long_arms_15_B}; mkdir -p "$D"
g++ -O3 -march=native -std=c++17 -pthread -o "$D/oracle" ../check_long_arms_8_B/oracle.cpp || exit 1
export ORACLE="$D/oracle"; ulimit -s unlimited
python3 check.py rough 300 1 > "$D/rough" || { cat "$D/rough"; exit 1; }
python3 check.py controls > "$D/controls" || { cat "$D/controls"; exit 1; }
cat "$D/rough" "$D/controls"
printf '%s\n' 0 1 2 3 4 5 6 7 | xargs -P 4 -I K sh -c 'python3 check.py real K > '"$D"'/real_K 2>&1; echo "exit $?" >> '"$D"'/real_K'
for K in 0 1 2 3 4 5 6 7; do cat "$D/real_$K"; done
if grep -L '^exit 0' "$D"/real_? | grep -q .; then echo FAILED; exit 1; fi
echo ALL PASSED
