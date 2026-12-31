#!/usr/bin/env python3
"""CLIMB.md section 7: every tree whose branches at z are leaves, 2-node paths, c (2 leaves) and s1 (3 leaves)
has a one-colour-low numbering with z at an end and at least 5(n-1)/6 - 4 different lengths."""
import random, sys
sys.path.insert(0, "../five7")
from check import lengths
from recipe import colour, star, comet, T

def build(ks, s, t):
    """ks: leaves per child of the c/s1 part (each 2 or 3); s 2-node paths; t leaves"""
    ks = sorted(ks, reverse=True); q = len(ks); K = sum(ks); a = K+1
    odd = q if q % 2 else q-1                      # for q even the last child is put apart
    y = [(odd-1)//2+i if i <= (odd-1)//2 else i-(odd+1)//2 for i in range(odd)] + ([q-1] if q % 2 == 0 and q else [])
    par, lab, x = [], [a-1], 0                     # z first, at the top of its colour's block
    kids = []
    for i in range(q):
        par.append(0); lab.append(a+y[i]); kids.append(len(par))
    for j in range(max(ks, default=0)):            # x = 1, 2, ... level by level
        for i in range(q):
            if ks[i] > j:
                x += 1; par.append(kids[i]); lab.append(a-1-x)
    n1 = len(lab)
    paths, leaves = [], []
    for _ in range(s):
        par.append(0); v = len(par); par.append(v); paths.append((v, len(par)))
    for _ in range(t):
        par.append(0); leaves.append(len(par))
    n = len(par)+1
    adj = {v: set() for v in range(n)}
    for v, u in enumerate(par, 1): adj[u].add(v); adj[v].add(u)
    col = colour(adj)
    f = comet(0, paths, col)                       # Rosa-Siran, z numbered 0
    n2c = 1+2*s                                    # glue the leaves: a star at z, numbered 0
    g = star(0, leaves)
    zc = col[0]
    P = dict(f)                                    # the comet, nested in the star's gap (the star's z side is z alone)
    for v in leaves: P[v] = 2*s+g[v]
    assert sorted(P.values()) == list(range(1+2*s+t))
    full = [None]*n                                # P nested in the gap of the rule's numbering
    for v in range(n1):
        full[v] = lab[v] if col[v] == zc else lab[v]+len(P)-1
    for v, u in P.items():
        if v: full[v] = a-1+u
    assert sorted(full) == list(range(n))
    assert max(full[v] for v in range(n) if col[v] == zc) < min([full[v] for v in range(n) if col[v] != zc] or [n])
    return par, full, n1

def rule_loss(q, ks):
    par, lab, n1 = build(ks, 0, 0)
    return n1-1-lengths(par, lab)

if __name__ == "__main__":
    worst = 0
    for q in range(1, 201):
        for r in sorted({0, 1, q//3, q//2, q-1, q}):
            worst = max(worst, rule_loss(q, [3]*r+[2]*(q-r))-q//2)
    print("c/s1 part, q <= 200: missing lengths <= q//2 +", worst)
    rng = random.Random(1); low = None
    for _ in range(4000):
        big = rng.choice([4, 12, 60])
        ks = [rng.choice([2, 3]) for _ in range(rng.randrange(big))]
        s, t = rng.randrange(big), rng.randrange(big)
        par, lab, _ = build(ks, s, t)
        d = lengths(par, lab) - 5*(len(par))/6
        low = d if low is None else min(low, d)
    print("4000 random whole trees: lengths - 5(n-1)/6 >= %.2f" % low)
    for q in (21, 201):
        for name, args in (("c", ([2]*q, 0, 0)), ("s1", ([3]*q, 0, 0)), ("2-paths", ([], q, 0))):
            par, lab, _ = build(*args)
            print("  %-8s q=%d: %d of %d" % (name, q, lengths(par, lab), len(par)))

    # what is left for the nesting rule: classes with b >= 2 only (p, s2, s3, Y, A, B)
    from climb import CLASSES, H_best
    deep = [i for i, c in enumerate(CLASSES) if c[1] >= 2]
    worst = 1
    for _ in range(3000):
        mix = [0]*8
        for i in rng.sample(deep, rng.choice([1, 2, 2, 3])): mix[i] = rng.randrange(20, 200)
        W = sum(m*c[0] for m, c in zip(mix, CLASSES))
        r = H_best(mix)[0]/W
        if r < worst: worst, at = r, mix
    print("nesting alone, branches with b >= 2, 3000 large mixes: lowest share %.4f at %s" % (worst, at))
