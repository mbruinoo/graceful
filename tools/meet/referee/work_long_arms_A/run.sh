set -e
cd "$(dirname "$0")"
python3 table.py
g++ -O2 -o excl excl.cpp && for L in 11 12 13; do ./excl $L; done
g++ -O2 -std=c++17 -o hunt hunt.cpp && ./hunt 0 300 1 && ./hunt 1 40 11 | tail -n 1
rm -f excl hunt
