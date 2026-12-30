"""Labels for a piece of whole stars (k-2 leaves each) at two nodes of one colour, a of them at u and k-a at w, u full:
for each difference and each length b of the kept edge at u.  Swap search; cert.py checks what comes out."""
import random


def find(k, a, r2, b, rng, tries=4000):
    """the repaired piece: x (number 0, up) - v (down) with a stars; k-a stars at w (down, number r2 seen from x)."""
    p, m = k - 1, k - 2                      # k(k-1) edges
    old = (-b) % k                           # v is down: its old number seen from x is -b
    for _ in range(tries):
        v = rng.randrange(k)
        tops = [rng.randrange(k) for _ in range(k)]
        N, D = [p + (i == old) for i in range(k)], [p + (i == b) for i in range(k)]
        N[v] -= 1
        D[-v % k] -= 1
        for i, t in enumerate(tops):
            N[t] -= 1
            D[(t - (v if i < a else r2)) % k] -= 1
        if min(N) < 0 or min(D) < 0:
            continue
        leaves = [y for y in range(k) for _ in range(N[y])]
        up = [t for t in tops for _ in range(m)]
        if (sum(up) - sum(leaves) - sum(d * c for d, c in enumerate(D))) % k:
            continue
        rng.shuffle(leaves)
        E = [-c for c in D]
        for t, y in zip(up, leaves):
            E[(t - y) % k] += 1
        err, n = sum(map(abs, E)), len(up)
        for _ in range(6000):
            if err == 0:
                out = [v]
                for i in range(k):
                    out += [tops[i]] + leaves[m * i:m * i + m]
                return out
            i, j = rng.randrange(n), rng.randrange(n)
            ch = [((up[i] - leaves[i]) % k, -1), ((up[j] - leaves[j]) % k, -1), ((up[i] - leaves[j]) % k, 1), ((up[j] - leaves[i]) % k, 1)]
            for d, s in ch:
                E[d] += s
            e = sum(map(abs, E))
            if e <= err or rng.random() < .02:
                err = e
                leaves[i], leaves[j] = leaves[j], leaves[i]
            else:
                for d, s in ch:
                    E[d] -= s
    return None


def piece(k, a, zero, seed=1):
    """zero: labelling for difference 0"""
    rng = random.Random(seed)
    T = '(' + '()' * (k - 2) + ')'
    d = {'k': k, 'cuts': [[0, T * a, 1], [0, T * (k - a), 0]], 'lab': {'0': zero}, 'repair': {}}
    for diff in range(1, k):                 # u has number 0, w has number diff, x has number b (u is down)
        L = [find(k, a, (diff - b) % k, b, rng) for b in range(k)]
        if None in L:
            return None
        d['repair'][str(diff)] = [0, L]
    return d
