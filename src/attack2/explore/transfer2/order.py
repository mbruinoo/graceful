"""T4: remove band leaves in increasing K(z) = |r_z - (n - tau_z)/2|, each removal checked by
Lemma LR on the current placement.  usage: python3 order.py N NV SEED"""
import sys, random
from fractions import Fraction as Fr
from collections import Counter
from chain import random_chain, random_chain_direct
REV = len(sys.argv) > 4  # negative control: reverse order
N, NV, seed = map(int, sys.argv[1:4]); rng = random.Random(seed); c = Counter()


def lr_removable(edges, v):
    (a, b), = [e for e in edges if v in e]
    r = abs(a - b)
    for e in edges:
        if v in e: continue
        lo, hi = min(e), max(e); L = hi - lo
        if (lo < v < hi) != (L > r): return False
    return True


for t in range(N):
    n, S, sv, kept, strats, beta = (random_chain_direct if NV >= 300 else random_chain)(rng, NV)
    tau = {}
    for i, a in enumerate(S[:len(sv)]):
        for x in kept[a]: tau[x] = i
    edges = [(0, s) for s in S] + [(S[tau[x]], x) for x in tau]
    key = {x: abs(abs(x - S[tau[x]]) - Fr(n - tau[x], 2)) for x in tau}
    order = sorted(tau, key=lambda x: key[x], reverse=REV)
    # track current labels: name -> label
    # arrays: lo/hi labels of each edge (current), leaf end, alive flags
    import numpy as np
    A = np.array([a for a, b in edges]); Bv = np.array([b for a, b in edges])
    alive = np.ones(len(edges), bool); idx = {b: i for i, (a, b) in enumerate(edges)}
    ok = True
    for v in order:
        i = idx[v]; g = Bv[i]; r = abs(Bv[i] - A[i])
        lo = np.minimum(A, Bv); hi = np.maximum(A, Bv); L = hi - lo
        m = alive.copy(); m[i] = False
        if np.any((((lo < g) & (g < hi)) != (L > r)) & m):
            ok = False; break
        alive[i] = False
        A = np.where(A > g, A - 1, A); Bv = np.where(Bv > g, Bv - 1, Bv)
        Ls = np.sort(np.abs(A - Bv)[alive])
        assert np.array_equal(Ls, np.arange(1, alive.sum() + 1))
    if ok:
        ok = bool(np.all(np.minimum(A, Bv)[alive] == 0))  # star at 0: nested, buildable by end insertions
    c['star' if ok else 'STUCK'] += 1
    if not ok: print('STUCK n', n, 'sv', sv, 'beta', beta, 'strats', strats)
print('NV', NV, dict(c))
