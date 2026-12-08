# The plan depends only on counts.  With odd arms of size 1 and even arms of size 2 no run-3/run-4 or
# long last run is available, so a plan found there works for every vector with the same (O, E).
# Prints the chosen skeleton for beta = 1 on the grid O, E <= M.
import sys
from recipe import plan
src = open('recipe.py').read()
M = int(sys.argv[1]); bad = 0
for O in range(0, M + 1):
    for E in range(0, M + 1):
        if O + E == 0: continue
        P = plan([1] * O + [2] * E, 1, maxspecial=0)
        if P is None: bad += 1; print('O=%d E=%d: no plan' % (O, E))
print('beta=1, O,E <= %d, sizes 1/2, no run-3/run-4: %d count pairs without plan' % (M, bad))
