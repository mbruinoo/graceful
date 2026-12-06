#!/usr/bin/env python3
"""Re-implementation of Theorem A from its statement alone, and a stress test."""
import random, sys, itertools
from core import check, all_deals, path_deal
from blocks import selfsim, symmetric_selfsim_sets, partitions, is_selfsim_perm

def int_partitions(n, maxp=None):
    if maxp is None: maxp = n
    if n == 0: yield []; return
    for p in range(min(n, maxp), 0, -1):
        for rest in int_partitions(n - p, p): yield [p] + rest

def glue(S, m, blocks):
    """S: deal on m edges. blocks: list of (I, psi, T) with T a deal on n edges (same n)."""
    k = 2 * m + 1
    out = [list(l) for l in S]
    for I, psi, T in blocks:
        for i in sorted(I):
            for leg in T:
                e = i; new = []
                for j, l in enumerate(leg):
                    if j > 0: e = psi[e]
                    new.append(k * l + e)
                out.append(new)
    return out

def deals_by_n(nmax):
    D = {}
    for n in range(1, nmax + 1):
        D[n] = []
        for legs in int_partitions(n):
            D[n] += all_deals(legs)
    return D

if __name__ == '__main__':
    random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    mmax = 7; nmax = 7
    D = deals_by_n(nmax)
    print('deals per n', {n: len(v) for n, v in D.items()})
    Sd = deals_by_n(mmax)
    tot = bad = 0
    for m in range(1, mmax + 1):
        sets = symmetric_selfsim_sets(m)
        # all psi for each set (cap)
        allpsi = {I: selfsim(I, want_all=True)[:20] for I in sets}
        for P in partitions(m, sets):
            trials = 300 if m <= 4 else 120
            for _ in range(trials):
                S = random.choice(Sd[m])
                n = random.randint(1, nmax)
                blocks = []
                for I in P:
                    psi = random.choice(allpsi[I]); assert is_selfsim_perm(I, psi)
                    blocks.append((I, psi, random.choice(D[n])))
                G = glue(S, m, blocks)
                ok, why = check(G)
                tot += 1
                if not ok:
                    bad += 1
                    if bad < 5: print('FAIL', m, P, S, blocks, why)
    print('random tests', tot, 'fail', bad)
    # exhaustive small: m<=3, every partition, every psi, n<=4, every assignment of deals of n edges to blocks
    tot = bad = 0
    for m in range(1, 4):
        sets = symmetric_selfsim_sets(m)
        allpsi = {I: selfsim(I, want_all=True) for I in sets}
        for P in partitions(m, sets):
            for S in Sd[m]:
                for n in range(1, 5):
                    for psis in itertools.product(*[allpsi[I] for I in P]):
                        for Ts in itertools.product(D[n], repeat=len(P)):
                            G = glue(S, m, list(zip(P, psis, Ts)))
                            ok, why = check(G); tot += 1
                            if not ok: bad += 1
    print('exhaustive m<=3 n<=4 tests', tot, 'fail', bad)
