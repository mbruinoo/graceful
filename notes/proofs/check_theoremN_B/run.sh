#!/bin/sh
# Reader B, Theorem N: about 4 minutes, one thread. join_trades.py needs ortools, the others numpy at most.
cd "$(dirname "$0")" || exit 1
python3 -B constants.py        # the constants, exact fractions
python3 -B rounds.py           # rounds, the path that holds i, the start with exceptions
python3 -B width.py            # section 4 from the definition of W
python3 -B outer_rules.py 1 3  # the fixed part of the outer opening on real trees: places, sums, room, (I1), (I4), (I4')
python3 -B join_trades.py 1 2  # section 6 end to end, trees given first, with trades and exceptions
