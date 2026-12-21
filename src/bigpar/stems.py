# stems.py N HMIN HMAX [J]: bracket strings of v (J spares, default 2) - bare stem - head, N dots in all, for every rooted head on HMIN..HMAX dots whose root has at least 2 children
import sys
from roots import levels
def s(L):
    o = ''; d = -1
    for x in L: o += ')' * (d - x + 1) + '('; d = x
    return o + ')' * (d + 1)
N, a, b = map(int, sys.argv[1:4]); J = int(sys.argv[4]) if len(sys.argv) > 4 else 2
for h in range(a, b + 1):
    st = N - 1 - J - h
    for L in levels(h):
        if L.count(1) >= 2: print('(' + '()' * J + '(' * st + s(L) + ')' * st + ')')
