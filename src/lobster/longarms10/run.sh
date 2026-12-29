# Checks of LONG_ARMS_10.md:  sh src/lobster/longarms10/run.sh   (about 25 minutes; python3 only)
set -e
cd "$(dirname "$0")"
python3 check.py                          # section 2: every junction, heights 1 to 8, and four controls
python3 tight.py                          # section 2: one junction at the exact limits of the conditions
python3 real.py                           # section 4: page six's program and page eight's whole-number step
python3 same.py                           # section 3: equal branches, greedy search
python3 indep.py                          # section 3: branches from independent families
python3 witness.py 0.125 0.1 9 4 0.487 0 40   # section 3: the empty set at height 9
python3 grow2.py 0.1 1 4                  # section 3: the same with the other line turned over
python3 cut.py 1 2 80                     # section 5, height 1, w = 1 and 2
SH=40 python3 cut.py 3/10 700             # section 5, height 1, w = 0.3
python3 cut2.py 3/10 250; python3 cut2.py 1 250   # section 5, height 2
python3 check2.py                         # page eleven
python3 real2.py                          # page eleven
