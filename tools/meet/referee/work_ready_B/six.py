"""6 inner nodes, own solver. The cones b + N d1 + ... + N dk with independent d are only part of what a line gives. When
a leaf-number vector is met outside them, it is searched for among ALL N-combinations of clean-set directions of all
lines; if found, that combination gives one more (shifted) sub-cone, and the decision is run again."""
import sys, collections, time
from multiprocessing import Pool
import cover_b
from cover_b import *
L = load(6); met = {canon(c['par'], c['p']) for _, c in L}
def lift_full(key, x):
    """every way found (one per line and isomorphism) to write x = b + sum n_d d -> new sub-cones"""
    par, p = skeletons(6)[key]; free = [i for i in range(1, 6) if i != p]; k = len(free); out = []
    for idx, (_, c) in enumerate(L):
        if canon(c['par'], c['p']) != key: continue
        S, own = clean_sets(c); V = {tuple(sum(own[l] == w for l in D) for w in range(6)) for D in S}
        for m in isos(c['par'], c['p'], par, p):
            back = {m[i]: i for i in range(6)}; b = tuple(c['cnt'][back[f]] for f in free)
            ds = [tuple(v[back[f]] for f in free) for v in V]; y = tuple(a - z for a, z in zip(x, b))
            if min(y) < 0: continue
            prev = {y: None}; todo = [y]; goal = None
            while todo and goal is None:
                u = todo.pop()
                if not any(u): goal = u; break
                for d in ds:
                    w = tuple(a - z for a, z in zip(u, d))
                    if min(w) >= 0 and w not in prev: prev[w] = (u, d); todo.append(w)
            if goal is None: continue
            n = collections.Counter(); u = goal
            while prev[u]: u, d = prev[u]; n[d] += 1
            for r in range(k, 0, -1):            # largest independent sets of directions
                got = 0
                for D in itertools.combinations(sorted(ds), r):
                    for ex in itertools.combinations(range(k), k - r):
                        B = [list(d) for d in D] + [[int(i == e) for i in range(k)] for e in ex]
                        I = inv([list(z) for z in zip(*B)])
                        if I is None: continue
                        sh = tuple(z + sum(n[d] * d[i] for d in n if d not in D) for i, z in enumerate(b))
                        out.append(dict(b=sh, D=D, I=I, r=r, cert=idx, m=m, sets=None)); got = 1; break
                if got: break
    return out
base = cover_b.cones
def f(key):
    par, p = skeletons(6)[key]; add = []; rounds = 0; t = time.time()
    cover_b.cones = lambda s, q, LL: (lambda r: (r[0], r[1], r[2], r[3] + add))(base(s, q, LL))
    while True:
        *_, o = settle(6, key, L, cap=40000, Ms=(1, 2) if not rounds else (2,))
        if o[0] != 'UNCOVERED' or rounds > 60: break
        new = lift_full(key, o[1])
        if not new: o = ('REAL HOLE', o[1]); break
        have = {(c['b'], c['D']) for c in add}; new = [c for c in new if (c['b'], c['D']) not in have]
        if not new: break
        add += new; rounds += 1
    return (par, p), rounds, o, round(time.time() - t, 1)
if __name__ == '__main__':
    r = collections.Counter()
    with Pool(4) as pool:
        for a, k, o, t in pool.imap_unordered(f, [q for q in sorted(met, key=str) if len(sys.argv) < 2 or str(skeletons(6)[q]) in sys.argv[1:]]): r[o[0]] += 1; print(a, 'extra rounds', k, o[:5], t, flush=True)
    print(dict(r), 'of', len(met), 'skeletons with stored lines;', len(skeletons(6)), 'skeletons in all')
