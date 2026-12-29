# Checks of LONG_ARMS_13.md:  sh src/lobster/longarms13/run.sh   (python3 and g++; about 15 minutes)
set -e
cd "$(dirname "$0")"
python3 check.py                 # every place of the junction, with three controls
python3 hole.py                  # the two gaps, place by place
python3 score.py                 # how small S may be
python3 brute.py 30000 20000 1000 50001.125 50005.125 49003.125 49005.125   # S put into every gap: fills near |B|, not |B| - S
python3 above.py                 # the junction used as a branch under page twelve's junctions: it does not compose yet
g++ -O3 -std=c++17 -o realize ../longarms6/realize.cpp
./realize certs/r10.txt 60       # a real tree of the new order, tested from the definition
rm -f realize
