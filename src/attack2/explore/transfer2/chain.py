"""Shared helpers: random diameter-4 chains and the band blocking relation.
A stage is a band placement: centre 0, c-neighbours S (blocks 1..p and m-q+1..m), band leaves
given as dict leaf -> arm (arm in S)."""
import sys, os, random
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'transfer'))
from tlib import alt_seq, choose_keep, d4_chain, graceful


def random_chain(rng, nv, oddfirst=None):
    """Random chain with about nv vertices.  Returns (n, S, order_sizes, kept dict, strategies)."""
    while True:
        beta = rng.choice([0, 1, 2, 3, rng.randint(0, 15)])
        mode = rng.choice(['small', 'big', 'wide', 'even'])
        sv = []; tot = 1 + beta
        while tot < nv:
            s = {'small': rng.randint(1, 4), 'big': rng.randint(5, 40),
                 'wide': rng.randint(1, 15), 'even': 2 * rng.randint(1, 8)}[mode]
            sv.append(s); tot += s + 1
        if len(sv) < 2: continue
        if (len(sv) + beta) % 2 == 0: beta += 1
        of = rng.random() < 0.5 if oddfirst is None else oddfirst
        rng.shuffle(sv)
        if of: sv.sort(key=lambda s: s % 2 == 0)
        for _ in range(20):
            strats = [rng.choice(['outer', 'inner', 'mixed', 'random', 'random']) for _ in sv]
            r = d4_chain(sv, strats, beta)
            if r:
                n, E, S = r
                kept = {a: sorted(x for (p, x) in E if p == a) for a in S}
                return n, S, sv, kept, strats, beta


def stages(n, S, sv, kept, rng=None, sub=False):
    """Yield (tag, leafarm dict) for every stage (whole pool at S[i], i>=0) and, if sub, every pair
    sub-step (pairs moved in random order)."""
    k = len(sv)
    pool = set(range(1, n + 1)) - set(S)
    done = {}
    holder = 0
    for i in range(k):
        A = S[i]
        if sub and holder != 0:
            sig = holder + A
            pairs = [(x, sig - x) for x in sorted(pool) if x < sig - x]
            pairs += [(x,) for x in pool if 2 * x == sig]
            rng.shuffle(pairs)
            cur = {x: holder for x in pool}
            for j, p in enumerate(pairs[:-1]):
                for x in p: cur[x] = A
                d = dict(done); d.update(cur)
                yield ('sub', i, j), d
        d = dict(done); d.update({x: A for x in pool})
        yield ('stage', i), d
        for x in kept[A]: done[x] = A
        pool -= set(kept[A])
        holder = A


def relation(leafarm):
    """Return (leaves array, isB array, block matrix) with block[v,w] = True iff P(v|w) FAILS,
    i.e. w must be removed before v."""
    L = np.array(sorted(leafarm)); a = np.array([leafarm[x] for x in L])
    lo = np.minimum(L, a); hi = np.maximum(L, a); r = hi - lo
    isB = a < L
    cover = (lo[None, :] < L[:, None]) & (L[:, None] < hi[None, :])   # cover[v,w]: w's bracket over v
    longer = r[None, :] > r[:, None]                                  # r_w > r_v
    block = cover != longer
    np.fill_diagonal(block, False)
    return L, isB, block, r


def check(leafarm):
    """Returns dict with booleans i, ii, iii and acyclic."""
    L, isB, block, r = relation(leafarm)
    B = np.where(isB)[0]; T = np.where(~isB)[0]
    ci = not block[np.ix_(B, B)].any()
    cii = not block[np.ix_(T, T)].any()
    I = block[np.ix_(B, T)]          # I[v] = T-leaves that must go before B-leaf v
    sizes = I.sum(1); order = np.argsort(sizes, kind='stable')
    Is = I[order]
    ciii = bool(np.all(Is[1:] >= Is[:-1])) if len(B) > 1 else True
    return dict(i=ci, ii=cii, iii=ciii)


def random_chain_direct(rng, nv):
    """Fast generator for big sizes: pick n and d, then at each step keep the forced part
    (one end of every run) plus random symmetric pairs / fixed point; arm sizes come out of the
    choice.  Every legal kept set has positive probability.  Returns (n, S, sv, kept, None, beta)."""
    while True:
        n = nv - 1
        d = rng.choice([3, 5, 7, 2 * rng.randint(2, max(2, nv // 20)) + 1])
        k = rng.randint(2, d); beta = d - k
        S = alt_seq(n, d)
        P = set(range(1, n + 1)) - set(S)
        kept = {}; sv = []; ok = True
        for t in range(k):
            if t == k - 1:
                K = set(P)
            else:
                sig = S[t] + S[t + 1]
                F = {x for x in P if sig - x not in P}
                pairs = [(x, sig - x) for x in sorted(P) if x < sig - x and sig - x in P]
                fixed = [x for x in P if 2 * x == sig]
                rng.shuffle(pairs)
                frac = rng.choice([0.0, 0.1, 0.3, 0.6, rng.random()])
                K = set(F)
                for pr in pairs[:int(frac * len(pairs))]: K |= set(pr)
                if fixed and rng.random() < 0.5: K.add(fixed[0])
                if not K or K == P: ok = False; break
            kept[S[t]] = sorted(K); sv.append(len(K)); P -= K
        if ok:
            return n, S, sv, kept, None, beta
