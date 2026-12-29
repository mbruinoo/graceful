# Checks of LONG_ARMS_2.md, one command: sh src/lobster/longarms2/run.sh   (a few minutes on 4 cores)
set -e
cd "$(dirname "$0")"
g++ -O2 -std=c++17 -o meet meet.cpp
for m in 0 1 2; do for s in 1 2 3 4; do echo "$m $((10*m+s))"; done; done | xargs -P4 -n2 sh -c './meet $0 60 $1 > out$0_$1.txt 2>out$0_$1.err'
cat out?_*.txt
cat out?_*.err | head
if grep -q " [1-9][0-9]* wrong" out?_*.txt; then exit 1; fi
rm -f meet out?_*.txt out?_*.err
