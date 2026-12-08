"""Transfer constructions (Hrnciar-Haviar style) and helpers.

A placement is (m, edges) with labels 0..m.  Transfer lemma (H-H 2001, via Superdock
arXiv:1403.1564 Lemma 2.44/2.46): leaves x,y of u may be moved to v when x+y = f(u)+f(v);
a single leaf x when 2x = f(u)+f(v); the same for whole branches using the labels of the
branch roots.  No label changes.
"""
import random, subprocess, os, itertools

HERE = os.path.dirname(os.path.abspath(__file__))


def graceful(m, edges):
    return sorted(abs(a - b) for a, b in edges) == list(range(1, m + 1))


def alt_seq(n, d):
    """n, 1, n-1, 2, ...  (first d terms)."""
    S = []; lo, hi = 1, n
    while len(S) < d:
        S.append(hi); hi -= 1
        if len(S) < d:
            S.append(lo); lo += 1
    return S


def choose_keep(P, s, sigma, strat):
    """P: set (symmetric about the previous centre).  Keep s labels so that the rest is
    symmetric under x -> sigma - x.  Returns kept set or None."""
    T = {x for x in P if sigma - x in P}
    F = P - T
    if len(F) > s:
        return None
    need = s - len(F)
    keep = set(F)
    c2 = sigma  # 2*centre
    fixed = c2 // 2 if c2 % 2 == 0 and (c2 // 2) in T else None
    pairs = sorted({(min(x, sigma - x), max(x, sigma - x)) for x in T if 2 * x != sigma},
                   key=lambda p: p[1] - p[0])
    if strat == 'outer':
        pairs = pairs[::-1]
    elif strat == 'mixed':
        o = pairs[::-1]; pairs = [p for pr in itertools.zip_longest(o, pairs) for p in pr if p]
        seen = set(); pp = []
        for p in pairs:
            if p not in seen: seen.add(p); pp.append(p)
        pairs = pp
    elif strat == 'random':
        random.shuffle(pairs)
    if need % 2 == 1:
        if fixed is None:
            return None
        keep.add(fixed); need -= 1
    for p in pairs:
        if need == 0:
            break
        keep |= set(p); need -= 2
    if need:
        return None
    return keep


def d4_chain(svec, strats, beta=0):
    """Diameter <= 4 tree: centre with arms of sizes svec (positive, in chain order) and beta
    centre leaves.  Degree d = len(svec)+beta must be odd.  Star K_{1,n} with centre 0, then
    transfers 0 -> S1 -> S2 -> ... ; S_i keeps svec[i] leaves.  strats: list of strategies per
    step.  Returns (n, edges, S) or None."""
    k = len(svec); d = k + beta; n = d + sum(svec)
    assert d % 2 == 1
    S = alt_seq(n, d)
    P = set(range(1, n + 1)) - set(S)
    edges = [(0, x) for x in S]
    for i in range(k):
        a = S[i]
        if i == k - 1:
            if len(P) != svec[i]:
                return None
            keep = P
        else:
            keep = choose_keep(P, svec[i], a + S[i + 1], strats[i])
            if keep is None:
                return None
        edges += [(a, x) for x in sorted(keep)]
        P = P - keep
    assert not P
    return n, edges, S


def d4_search(svec, beta, tries=60, rng=random):
    """Odd-degree centre at 0.  H-H order: odd arms first, then even arms, centre leaves last.
    Tries strategy vectors and permutations within the odd/even classes.  Returns
    (n, edges, S, order) or None."""
    odd = [s for s in svec if s % 2]; even = [s for s in svec if s % 2 == 0]
    for t in range(tries):
        if t == 0:
            o, e = sorted(odd), sorted(even)
        elif t == 1:
            o, e = sorted(odd, reverse=True), sorted(even, reverse=True)
        else:
            o, e = odd[:], even[:]; rng.shuffle(o); rng.shuffle(e)
        order = o + e
        for strat in ('outer', 'inner', 'mixed', 'random'):
            r = d4_chain(order, [strat] * len(order), beta)
            if r:
                return r + (order,)
            # mixed strategy vectors: outer for odd part, inner for even part, and vice versa
        for sv in (['outer'] * len(o) + ['inner'] * len(e), ['inner'] * len(o) + ['outer'] * len(e)):
            r = d4_chain(order, sv, beta)
            if r:
                return r + (order,)
    return None


def graft_star_at_zero(n, edges, s):
    """Graft the caterpillar c-u-(s leaves) at the 0-vertex c by end insertions:
    u at top (n+1) joined to 0, then s points at the bottom joined to the top vertex u.
    Each end insertion is an insertion at gap 0 or m+1 (Lemma IC (i)), so buildability is
    preserved (Theorem G)."""
    m = n + 1
    E = list(edges) + [(0, m)]
    for _ in range(s):
        E = [(a + 1, b + 1) for a, b in E]
        m += 1
        E.append((0, m))  # new bottom point 0 joined to top vertex (u stays on top)
    return m, E


def complement(m, edges):
    return m, [(m - a, m - b) for a, b in edges]


def peel_batch(items, restarts=20, budget=200000):
    """items: list of (m, edges).  Returns list of result strings from ./peel."""
    exe = os.path.join(HERE, 'peel')
    inp = '\n'.join(str(m) + ' ' + ' '.join(f'{a} {b}' for a, b in e) for m, e in items) + '\n'
    out = subprocess.run([exe, str(restarts), str(budget)], input=inp, capture_output=True,
                         text=True).stdout.split('\n')
    return out[:len(items)]


def tree_shape_d4(edges, centre=0):
    adj = {}
    for a, b in edges:
        adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    arms = sorted(len(adj[u]) - 1 for u in adj[centre])
    return arms
