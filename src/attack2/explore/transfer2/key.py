"""T3: global ranking key K(z) = |r_z - Z_{tau_z + off}|; how do ties resolve?
usage: python3 key.py N NV SEED"""
import sys, random
from fractions import Fraction as Fr
from collections import Counter
from chain import random_chain, relation
N, NV, seed = map(int, sys.argv[1:4]); rng = random.Random(seed); c = Counter()
for t in range(N):
    n, S, sv, kept, strats, beta = random_chain(rng, NV)
    tau = {}
    for i, a in enumerate(S[:len(sv)]):
        for x in kept[a]: tau[x] = i
    la = {x: S[tau[x]] for x in tau}
    L, isB, block, r = relation(la)
    Z = lambda s: Fr(n, 2) - Fr(s, 2)
    for vi in range(len(L)):
        if not isB[vi]: continue
        for wi in range(len(L)):
            if isB[wi]: continue
            tv, tw = tau[L[vi]], tau[L[wi]]
            for off in (0, Fr(1, 2), 1):
                kw = abs(r[wi] - Z(tw + off)); kv = abs(r[vi] - Z(tv + off))
                if kw == kv:
                    c[('tie off', off, 'w first' if block[vi, wi] else 'v first',
                       'w later' if tw > tv else 'w earlier', 'side', 'same' if (r[wi] - Z(tw+off)) * (r[vi] - Z(tv+off)) > 0 else 'opp')] += 1
                elif (kw < kv) != block[vi, wi]: c[('bad', off)] += 1
                else: c[('ok', off)] += 1
for k in sorted(c, key=str): print(k, c[k])
