#!/usr/bin/env python3
"""Is the symmetry hypothesis I_t = -I_t used?  Look for partitions of W into self-similar blocks,
some not symmetric, and test the construction with down-edges."""
import itertools, random
from blocks import selfsim
from thmA import glue, deals_by_n
from core import check
random.seed(3)
D = deals_by_n(5)
for m in range(1, 6):
    W = list(range(-m, m + 1)); sets = {}
    for r in range(1, len(W) + 1):
        for c in itertools.combinations(W, r):
            p = selfsim(c)
            if p is not None: sets[frozenset(c)] = p
    # partitions
    res = []
    def rec(left, cur):
        if not left: res.append(list(cur)); return
        x = min(left)
        for s in sets:
            if x in s and s <= left: cur.append(s); rec(left - s, cur); cur.pop()
    rec(frozenset(W), [])
    nonsym = [P for P in res if any(frozenset(-x for x in b) != b for b in P)]
    fails = 0
    for P in nonsym:
        for _ in range(50):
            n = random.randint(2, 5)
            S = [[x] for x in range(1, m + 1)]  # star deal on m edges
            G = glue(S, m, [(I, sets[I], random.choice(D[n])) for I in P])
            if not check(G)[0]: fails += 1
    print(m, 'partitions', len(res), 'with a nonsymmetric block', len(nonsym), 'example', [sorted(b) for b in nonsym[0]] if nonsym else None, 'fails', fails)
