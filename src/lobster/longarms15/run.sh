# Checks of LONG_ARMS_15.md:  sh src/lobster/longarms15/run.sh   (python3 and g++; about 3 minutes)
set -e
cd "$(dirname "$0")"
python3 rows15.py                # section 2: the rows at any parent stretches, with two controls that must miss places
python3 measure.py               # section 4: missing length of the rows when nothing is asked of X - Y
python3 trees.py                 # section 5: certificates, one per row, and a spoilt copy
g++ -O3 -std=c++17 -o realize ../longarms6/realize.cpp
for f in inside R3 R4; do ./realize certs/$f.txt 90; done
if ./realize certs/control.txt 90; then echo "CONTROL ACCEPTED: WRONG"; exit 1; fi
rm -f realize
