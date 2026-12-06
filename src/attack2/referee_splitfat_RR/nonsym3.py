#!/usr/bin/env python3
"""Partitions of W=[-m,m] into self-similar blocks with at least one non-symmetric block (m=6,7),
and what the Theorem A construction does with them (symmetry hypothesis dropped)."""
import itertools, random, sys
from blocks import selfsim
from thmA import glue, deals_by_n
from core import check
random.seed(5)
D = deals_by_n(5)
for m in (6, 7):
    W = list(range(-m, m + 1)); sets = {}
    for r in range(1, len(W) + 1):
        for c in itertools.combinations(W, r):
            if sum(c) != 0: continue
            p = selfsim(c)
            if p is not None: sets[frozenset(c)] = p
    res = []
    def rec(left, cur):
        if not left: res.append(list(cur)); return
        x = min(left)
        for s in sets:
            if x in s and s <= left: cur.append(s); rec(left - s, cur); cur.pop()
    rec(frozenset(W), [])
    nonsym = [P for P in res if any(frozenset(-x for x in b) != b for b in P)]
    print(m, 'partitions', len(res), 'nonsym', len(nonsym))
    for P in nonsym[:3]:
        print('  ', [sorted(b) for b in P])
        f = 0; t = 0; fu = 0; tu = 0
        S = [[x] for x in range(1, m + 1)]
        for _ in range(200):
            n = random.randint(2, 5)
            Ts = [random.choice(D[n]) for _ in P]
            allup = all(all((leg[j] > (leg[j-1] if j else 0)) for j in range(len(leg))) for T in Ts for leg in T)
            G = glue(S, m, [(I, sets[I], T) for I, T in zip(P, Ts)])
            ok = check(G)[0]
            if allup: tu += 1; fu += (not ok)
            else: t += 1; f += (not ok)
        print('   with some down edge: fails %d/%d ; all edges up: fails %d/%d' % (f, t, fu, tu))
