# Checks of LONG_ARMS_12.md:  sh src/lobster/longarms12/run.sh   (python3 and g++; sections 5 and 6 are searches)
set -e
cd "$(dirname "$0")"
python3 three.py check                                   # section 1: the lemma, exact
python3 checka.py                                        # section 2: the claim, heights 1 to 6, with controls
g++ -O3 -std=c++17 -o realize ../longarms6/realize.cpp   # real trees from the two saved solutions
./realize certs/three_a.txt 2000
./realize certs/three_b.txt 2000
rm -f realize
python3 full.py                                          # section 5
python3 full2.py                                         # section 5 (about 10 minutes)
for w in 3/10 1; do timeout 1500 python3 grow.py $w 5 240 three || true; timeout 1500 python3 grow.py $w 5 240 three nocut || true; done   # section 6
