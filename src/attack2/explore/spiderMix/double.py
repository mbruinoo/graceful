#!/usr/bin/env python3
"""DOUBLING (window gluing with m = 0, k = 2).  Given deals D1, D2 on n edges, a 2-lift is a deal of the union
   spider on 2n edges in which every label x of copy i becomes 2x - b_i(x) and every number c becomes 2c or 2c-1.
   Bits: b_1(x) in {0,1} for x = 1..n, b_2 = 1 - b_1, b(centre) = 0.  An edge P -> C (direction s) gets number
   2c - [bit flips], and a flip is allowed only 0->1 going up or 1->0 going down; for each c exactly one of the two
   copies' c-edges flips.  Counts, over all ordered pairs of deals on n edges, how many have a 2-lift.
   Usage: double.py NMAX [noleaf]"""
import sys, itertools
from test_splitfat import all_deals, parts
from splitfat import build, verify, labels_of
def edges(deal):
    out = {}
    for leg, ls in zip(deal, labels_of(deal)):
        prev = 0
        for w, x in zip(leg, ls):
            out[abs(w)] = (prev, x, 1 if w > 0 else -1); prev = x
    return out
def lift(D1, D2, n):
    E1, E2 = edges(D1), edges(D2)
    for bits in itertools.product((0, 1), repeat=n):
        b1 = (0,) + bits; b2 = (0,) + tuple(1 - x for x in bits)
        ok = True
        for c in range(1, n + 1):
            f = []
            for E, b in ((E1, b1), (E2, b2)):
                P, C, s = E[c]
                if b[P] == b[C]: f.append(0)
                elif (s == 1 and b[P] == 0) or (s == -1 and b[P] == 1): f.append(1)
                else: ok = False; break
            if not ok or sum(f) != 1: ok = False; break
        if ok:
            # build and verify
            big = []
            for D, b in ((D1, b1), (D2, b2)):
                for leg, ls in zip(D, labels_of(D)):
                    prev = 0; nl = []
                    for x in ls:
                        X = 2 * x - b[x]; nl.append(X - prev); prev = X
                    big.append(nl)
            assert verify(big)[0], (D1, D2, bits)
            return big
    return None
if __name__ == '__main__':
    NMAX = int(sys.argv[1]); noleaf = len(sys.argv) > 2
    for n in range(2, NMAX + 1):
        ds = [d for p in parts(n) if not (noleaf and 1 in p) for d in all_deals(list(p))]
        tot = hit = 0; ex = None
        for D1 in ds:
            for D2 in ds:
                tot += 1
                r = lift(D1, D2, n)
                if r: hit += 1; ex = ex or (D1, D2, r)
        print('n=%d deals=%d ordered pairs=%d with a 2-lift=%d  example: %s' % (n, len(ds), tot, hit, ex)); sys.stdout.flush()
