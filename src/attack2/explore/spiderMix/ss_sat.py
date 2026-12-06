#!/usr/bin/env python3
"""SAT certificates for self-similar sets: find a permutation psi of I with jumps {psi(x)-x} = I.
   Usage: ss_sat.py punct MMAX      (punctured windows [-m,m] minus 0, m = 3..MMAX)
          ss_sat.py set a b c ...  (any set)
   Every certificate found is re-checked directly."""
import sys
from pysat.solvers import Cadical153
from pysat.card import CardEnc, EncType
def find(I):
    I = list(I); S = set(I); var = {}; cnt = [0]
    def v(a, b):
        if (a, b) not in var: cnt[0] += 1; var[(a, b)] = cnt[0]
        return var[(a, b)]
    for a in I:
        for b in I:
            if b - a in S: v(a, b)
    cls = []
    def exactly_one(lits):
        nonlocal cls
        if not lits: cls.append([]); return
        enc = CardEnc.equals(lits=lits, bound=1, top_id=cnt[0], encoding=EncType.seqcounter)
        cnt[0] = max(cnt[0], enc.nv); cls += enc.clauses
    for a in I: exactly_one([var[(a, b)] for b in I if (a, b) in var])
    for b in I: exactly_one([var[(a, b)] for a in I if (a, b) in var])
    for j in I: exactly_one([var[(a, a + j)] for a in I if (a, a + j) in var])
    with Cadical153(bootstrap_with=cls) as s:
        if not s.solve(): return None
        model = set(x for x in s.get_model() if x > 0)
    psi = {a: b for (a, b), x in var.items() if x in model}
    assert sorted(psi) == sorted(I) and sorted(psi.values()) == sorted(I) and sorted(psi[x] - x for x in I) == sorted(I)
    return psi
if __name__ == '__main__':
    if sys.argv[1] == 'punct':
        for m in range(1, int(sys.argv[2]) + 1):
            I = [x for x in range(-m, m + 1) if x]
            p = find(I)
            print(m, 'none' if p is None else ' '.join('%d>%d' % (x, p[x]) for x in I)); sys.stdout.flush()
    else:
        I = list(map(int, sys.argv[2:])); p = find(I); print(p)
