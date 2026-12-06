#!/usr/bin/env python3
"""B3: no symmetric self-similar set of size 2 or 4 (any elements up to A).  B4: punctured window
P_m self-similar (own SAT encoding, pysat), odd self-similar permutations vs m mod 4."""
import itertools, sys
from blocks import selfsim, is_selfsim_perm
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool

def sat_selfsim(I):
    I = sorted(I); S = set(I); pool = IDPool(); cl = []
    var = {}
    for x in I:
        for d in I:
            if x + d in S: var[(x, d)] = pool.id((x, d))
    bad = [False]
    def exactly_one(lits):
        if not lits: bad[0] = True; return
        enc = CardEnc.equals(lits=lits, bound=1, vpool=pool, encoding=EncType.seqcounter)
        cl.extend(enc.clauses)
    for x in I: exactly_one([v for (y, d), v in var.items() if y == x])
    for d in I: exactly_one([v for (y, e), v in var.items() if e == d])
    for t in I: exactly_one([v for (y, e), v in var.items() if y + e == t])
    if bad[0]: return None
    s = Cadical153(bootstrap_with=cl)
    if not s.solve(): return None
    mod = set(l for l in s.get_model() if l > 0)
    return {x: x + d for (x, d), v in var.items() if v in mod}

if __name__ == '__main__':
    A = 40
    s2 = [a for a in range(1, A + 1) if selfsim([a, -a]) is not None]
    s4 = [(a, b) for a in range(1, A + 1) for b in range(a + 1, A + 1) if selfsim([a, -a, b, -b]) is not None]
    print('B3 size-2 symmetric self-similar (a<=%d):' % A, s2, ' size-4:', s4)
    
    for m in range(1, 31):
        P = [x for x in range(-m, m + 1) if x]
        psi = sat_selfsim(P)
        print('P_%d' % m, 'self-similar' if psi and is_selfsim_perm(P, psi) else 'NOT', end='; ')
    print()
    for m in range(1, 13):
        P = [x for x in range(-m, m + 1) if x]
        ps = selfsim(P, odd=True)
        if ps is not None: assert is_selfsim_perm(P, ps) and all(ps[-x] == -ps[x] for x in P)
        print('odd m=%d (m mod 4=%d):' % (m, m % 4), ps is not None)
