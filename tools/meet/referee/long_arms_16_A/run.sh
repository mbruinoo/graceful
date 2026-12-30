# Referee A on LONG_ARMS_16.md:  sh tools/meet/referee/long_arms_16_A/run.sh   (python3 and g++; about 15 minutes)
set -e
cd "$(dirname "$0")"
python3 scan.py 40     # rows at extreme sizes; the last two blocks are the controls (equal sizes; sizes growing upward)
python3 mixed.py       # unlike stacks, big/small almost 2.9, eight levels
python3 lead.py        # measured only: the eighth of condition 3 can be a half
g++ -O3 -std=c++17 -o oracle ../../../../notes/proofs/check_long_arms_8_B/oracle.cpp
export ORACLE="$PWD/oracle"
python3 real.py join; python3 real.py join nocolour; python3 real.py join offbyone; python3 real.py deep
rm -f oracle
