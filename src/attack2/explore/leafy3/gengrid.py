# Star-skeleton grid: gengrid.py k BMAX SMAX -> all S<beta>;s1>=...>=sk with beta <= BMAX, arms <= SMAX.
import sys, itertools
from genstar import tree
k, B, S = map(int, sys.argv[1:4])
for b in range(1, B + 1):
    for s in itertools.combinations_with_replacement(range(S, 0, -1), k):
        print(f'S{b};' + ','.join(map(str, s)), ' '.join(f'{x}-{y}' for x, y in tree(b, s)))
