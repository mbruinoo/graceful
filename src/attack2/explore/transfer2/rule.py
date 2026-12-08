"""T2: pivot rule vs direct relation; candidate ranking keys.  usage: python3 rule.py N NV SEED"""
import sys, random
from fractions import Fraction as Fr
from collections import Counter
from chain import random_chain, stages, relation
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
            mu = -((-(tv + tw)) // 2)
            pred = abs(r[wi] - Z(mu)) < abs(r[vi] - Z(mu))
            c['rule ok' if pred == block[vi, wi] else 'rule BAD'] += 1
            for off in (0, Fr(1, 2), 1):
                kw = abs(r[wi] - Z(tw + off)); kv = abs(r[vi] - Z(tv + off))
                if kw != kv and (kw < kv) != block[vi, wi]: c['key off=%s bad' % off] += 1
print(dict(c))
