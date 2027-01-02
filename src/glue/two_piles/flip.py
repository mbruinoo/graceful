#!/usr/bin/env python3
"""Section 3, P odd: how many leaves the pile on P gets is even or odd; which of the two, for one group or one left-over pair alone, at each kind of parent.
For every free choice the parity is found by dealing the classes in use, one by one. usage: flip.py"""
import collections
from core import FORM
def parity(P, M, nums, lens):
    """parity of the number of leaves at P forced by these numbers and lengths; None if they clash"""
    if len(set(nums)) < len(nums) or len(set(lens)) < len(lens) or any(not 0 < a <= M or a == P for a in nums+lens): return None
    tot = 0
    for c in {min(a % P, -a % P) for a in nums+lens}:
        R = [a for a in (c, P-c, P+c) if a <= M]; ns = [a for a in R if a not in nums]; ls = [a for a in R if a not in lens]
        if len(ns) != len(ls): return None
        ks = set()
        def go(i, got, k):
            if i == len(ns): ks.add(k % 2); return
            for l, h in ((ns[i], 0), (abs(ns[i]-P), 1)):
                if l in ls and l not in got: go(i+1, got | {l}, k+h)
        go(0, frozenset(), 0)
        if len(ks) != 1: return None
        tot += ks.pop()
    return tot % 2
PAR = {'11': (-1, -1), '12': (-1, 0, -1), '222': (-1, 0, -1, 2, -1, 4), '1+1': (-1, 0, 1), '1+2': (-1, 0, 0, 1, 2)}      # parent of each node inside the group
PAR['1+2'] = (-1, 0, 1, 0, 3)
for P in (601, 607):
    M = P+60; res = collections.defaultdict(collections.Counter)
    for name, gs in (('low', (-1, -2, -3, -7)), ('top', (P+50, P+51)), ('free number', (100, 251, 400, 555)), ('number j', (3, 6, 12)), ('number P-j', (P-1, P-2, P-6))):
        for g in gs:
            for k, F in FORM.items():
                for x in range(1, P):
                    for y in (range(3, P, 37) if k == '222' else (1,)):
                        r = [a % P for a in F(g, x, y)]
                        if 0 in r: continue
                        for par in (PAR[k],) if k != '1+2' else ((-1, 0, 1, 0, 3), (-1, 0, 1, 2, 3)):
                            l = [abs(a-(g if q < 0 else r[q])) for a, q in zip(r, par)]; z = parity(P, M, r, l)
                            if z is not None: res[name, k, par if k == '1+2' else ''][z] += 1
    print('P =', P)
    for a, c in sorted(res.items()): print('  ', *a, 'even', c[0], 'odd', c[1])
    for j in range(1, 13):                                              # a 2 left over at the low node -j
        out = {}
        i2, i3 = pow(2, -1, P), pow(3, -1, P)
        for w, (a, b) in {'A': (-j*i3, -2*j*i3), 'B': (j, 2*j), 'H': (-j*i2, -j*i2*i2)}.items(): a %= P; b %= P; out[w] = parity(P, M, [a, b], [a+j, abs(a-b)])
        print('   left over at', -j, 'P mod 3 =', P % 3, 'mod 4 =', P % 4, out, end=';' if j % 2 else '\n')
