# tab.py FILES: merge mine.cpp tallies; per r a table of the live percentage, rows e (end demand, 6 = 6 or more), columns i (interior)
import sys
from collections import defaultdict
T = defaultdict(lambda: [0, 0])
for f in sys.argv[1:]:
    for l in open(f): r, e, i, a, b = map(int, l.split()); T[r, e, i][0] += a; T[r, e, i][1] += b
for r in range(2, 8):
    print(f'r={r} missing; columns i = 0..6'); 
    for e in range(7):
        row = [T.get((r, e, i)) for i in range(7)]
        if any(row): print(f'  e={e} ', ' '.join('     -     ' if not x else f'{100*x[0]/sum(x):4.0f}%({sum(x)})'.ljust(11) for x in row))
