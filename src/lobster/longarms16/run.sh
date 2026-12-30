# Checks of LONG_ARMS_16.md:  sh src/lobster/longarms16/run.sh   (python3 and g++; about 7 minutes)
set -e
cd "$(dirname "$0")"
python3 scan.py 20000000 300 40 400    # section 6: share of places built, with the control (8 end stretches)
python3 order.py                       # the small stretches must grow downward
python3 trees.py                       # certificates for real trees, and a spoilt copy
g++ -O3 -std=c++17 -o realize ../longarms6/realize.cpp
./realize certs/upside.txt 80
./realize certs/two.txt 50
if ./realize certs/control.txt 80; then echo "CONTROL ACCEPTED: WRONG"; exit 1; fi
rm -f realize
