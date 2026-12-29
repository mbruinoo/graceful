# Checks of LONG_ARMS_6.md, one command: sh src/lobster/longarms6/run.sh   (a few minutes; needs g++ and python3)
# 1. rough labellings built by the rule of section 2 for random skeletons of heights 1 to 6, checked in exact fractions
# 2. real trees built from the saved solutions in certs/ and their alpha-labellings tested from the definition
# (certs were written by: python3 ride.py cert H seed w1 certs/hH_seed.txt, w1 = 1/10 for H = 2 and 1/4 for H = 3)
set -e
cd "$(dirname "$0")"
for h in 1 2 3 4 5 6; do python3 ride.py $h 20 1; done
g++ -O3 -std=c++17 -o realize realize.cpp
./realize certs/h2_1.txt 4000
./realize certs/h2_2.txt 4000
./realize certs/h2_3.txt 4000
rm -f realize
