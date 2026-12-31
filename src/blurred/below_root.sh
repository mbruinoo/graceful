# from the repository root; about 30 minutes, one thread; needs numpy, scipy, g++
export WEAVE_TMP=${WEAVE_TMP:-$(mktemp -d)} PYTHONDONTWRITEBYTECODE=1
P=src/blurred/below_root.py
python3 $P start
python3 $P 6 4 16 100000 cubic-any 3 21
python3 $P 6 4 14 100000 mixed-any 3 12
python3 $P 6 4 12 100000 cubic-even 3 4
python3 $P 6 4 14 100000 mixed-oddlegs 3 6
python3 $P 7 5 14 90000 mixed-any 1 3
python3 $P 7 5 17 90000 four-any 1 14
python3 $P 7 5 16 90000 five-any 1 15
python3 $P 7 5 16 90000 six-any 1 16
