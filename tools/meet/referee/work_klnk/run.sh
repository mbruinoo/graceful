# Referee A, klnk. About 3 minutes, one process, about 3 GB. g++, python3.
cd "$(dirname "$0")"; B=$(mktemp -d)
g++ -O2 -march=native -o $B/whole whole.cpp && g++ -O2 -march=native -o $B/lemma lemma.cpp || exit 1
python3 constants.py
for a in "7 s path eq 1" "7 d bin mix 2" "8 d path hubs 3" "3 3 s rand mix 4" "11 s bin eq 5"; do $B/whole $a; done
echo "controls, must FAIL"; for a in "7 s path eq 1 noC2" "7 d bin mix 2 noC2" "7 s path eq 1 idHall"; do $B/whole $a; done
for a in "1000003 2 1 ok" "1000003 6 2 ok" "1000003 6 3 ok" "100003 3 4 ok"; do $B/lemma $a; done
echo "control, must FAIL"; $B/lemma 100003 3 4 fewsupply
rm -rf $B
