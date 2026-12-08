# Lobster rule, corrected (see EXPECTED E10).  python3 lobster2.py N COUNT SEED MODE   (MODE cond | arb)
# Tree: longest skeleton path T_0..T_{L+1}; every interior vertex T_1..T_L has exactly p pendants.
# Rule: spine S_j = T_j (j = 1..L), start at S_1 (its pendants: T_0 and its own p), star seed of S_1,
# sided order (right list spine-first, left list pendants-first), r = least r that works is reported
# next to the rule's r = 1 + max over j of (total leaves of the pendants of S_j).
import sys, random, collections
from walk import build
SIDED = [{'a': 'flat', 'b': 'deep'}, {'a': 'deep', 'b': 'flat'}]

def make(tl, pl):
    """tl[j] = leaves of T_j (j=0..L+1); pl[j] = list of leaf counts of T_j's pendants (j=1..L)."""
    adj = collections.defaultdict(list); nxt = [0]
    def new(): v = nxt[0]; nxt[0] += 1; adj[v]; return v
    def link(a, b): adj[a].append(b); adj[b].append(a)
    T = [new() for _ in tl]
    for i in range(len(T) - 1): link(T[i], T[i + 1])
    for j, v in enumerate(T):
        for _ in range(tl[j]): link(v, new())
        for lp in pl[j]:
            q = new(); link(v, q)
            for _ in range(lp): link(q, new())
    return dict(adj), T

def groups(tl, pl):
    """pendant groups as the rule sees them: S_1 = T_1 gets T_0 as an extra pendant, S_L gets T_{L+1}."""
    L = len(tl) - 2
    g = [list(pl[j]) for j in range(L + 2)]
    g[1] = g[1] + [tl[0]]; g[L] = g[L] + [tl[L + 1]]
    return g

def variants(T):
    onpath = set(T)
    out = []
    for tb in (0, 1):                     # ties in height: path vertex first (0) or last (1)
        t = (lambda v: (0 if v in onpath else 1)) if tb == 0 else (lambda v: (1 if v in onpath else 0))
        deep = lambda info, v, t=t: (-info['h'][v], t(v), v)
        flat = lambda info, v, t=t: (info['h'][v], t(v), v)
        out += [{'a': flat, 'b': deep}, {'a': deep, 'b': flat}]
    return out

def rule(tl, pl, r, starts=(1,)):
    adj, T = make(tl, pl)
    res = 'seed'
    for j in starts:
        X = T[j] if j >= 0 else T[len(T) + j]
        if len(adj[X]) < 2 * r - 1: continue
        for pr in variants(T):
            res, _ = build(adj, X, len(adj[X]), r, pr)
            if res == 'ok': return 'ok'
    return res

def cond(tl, pl):
    L = len(tl) - 2; g = groups(tl, pl)
    r = 1 + max(sum(g[j]) for j in range(1, L + 1))
    deg = lambda j: tl[j] + len(pl[j]) + 2
    ok = deg(1) >= 2 * r - 1 and all(deg(j) - 1 >= r for j in range(2, L + 1))
    return ok, r

def sample(N, R, mode):
    while True:
        p = R.randint(1, 3); L = R.randint(2, 14); lmax = R.randint(1, 5)
        if p >= 2 and L % 2 == 1 and EVEN: L += 1
        pl = [[]] + [[R.randint(1, lmax) for _ in range(p - (j in (1, L)))] for j in range(1, L + 1)] + [[]]
        tl = [R.randint(1, lmax)] + [0] * L + [R.randint(1, lmax)]
        r = 1 + max(sum(groups(tl, pl)[j]) for j in range(1, L + 1))
        for j in range(1, L + 1):
            need = (2 * r - 1 - p - 1) if j == 1 else (r - p - 1) + (j == L)
            tl[j] = max(1, need) + (R.randint(0, r) if mode == 'cond' else 0)
            if mode == 'arb': tl[j] = R.randint(1, 2 * r)
        n = sum(tl) + len(tl) + sum(len(x) + sum(x) for x in pl)
        if n > N: continue
        for _ in range(N - n): tl[R.randint(1, L)] += 1
        return tl, pl

import os
STARTS = (1, -2)
EVEN = os.environ.get('EVEN', '1') == '1'
if __name__ == '__main__':
    N, C, sd, mode = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    R = random.Random(sd); tab = collections.Counter(); shown = 0
    for i in range(C):
        tl, pl = sample(N, R, mode)
        c, r = cond(tl, pl)
        res = rule(tl, pl, r, starts=STARTS)
        tab[(c, res == 'ok')] += 1
        if c != (res == 'ok') and shown < 4:
            shown += 1
            anyr = [rr for rr in range(2, 40) if rule(tl, pl, rr, starts=(0, 1, -2, -1)) == 'ok']
            print(f'  disagree: cond {c} build {res} r {r}; r that work: {anyr}; T leaves {tl} pendants {pl}')
    print(f'n={N} mode={mode}: (condition, built) -> {dict(tab)}')
