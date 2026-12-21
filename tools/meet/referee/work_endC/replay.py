#!/usr/bin/env python3
"""Referee end_C: run the argument itself. Random chains in each class, pushed towards many end changes, are rewritten by the
recursion below, and EVERY move of the new chain is checked from the definition (classify of eg.cpp, rewritten).
A chain is a list of groups of dots (start edge first); each line of it is the final line restricted to the dots placed so far.
usage: replay.py MAXDOTS CHAINS SEED"""
import sys, random
from collections import Counter
def lens(order, E):
    p = {x: i for i, x in enumerate(order)}
    return [(abs(p[a]-p[b]), a, b) for a, b in E if a in p and b in p]
def graceful(o, E): return sorted(l for l, _, _ in lens(o, E)) == list(range(1, len(o)))
def pairflags(o, E, x, y):
    """bits for x first, y second: 4 graceful halfway, 2 one-band, 1 near-miss"""
    h = [z for z in o if z != y]; H = lens(h, E); C = Counter(l for l, _, _ in H); top = len(h)-1
    if len(H) != top: return 0
    dup = [l for l in range(1, top+1) if C[l] == 2]; mis = [l for l in range(1, top+1) if C[l] == 0]
    if not dup and not mis: return 4
    if len(dup) != 1 or len(mis) != 1: return 0
    lx = [l for l, a, b in H if x in (a, b)][0]; ly = [l for l, a, b in lens(o, E) if y in (a, b)][0]
    return 2 | (mis[0] == dup[0]+1 and lx == dup[0] and ly == dup[0]+2)
def legal(o, E, g, X):
    """the move that adds the group g and gives the line o"""
    old = [z for z in o if z not in g]
    if not graceful(old, E) or not graceful(o, E): return False
    for x in g:
        nb = [a+b-x for a, b in E if x in (a, b) and a+b-x in o]
        if len(nb) != 1 or nb[0] in g: return False
    if len(g) == 1: return True
    f = pairflags(o, E, g[0], g[1]) | pairflags(o, E, g[1], g[0])
    return {'T': False, 'N': bool(f & 1), 'B': bool(f & 3), 'A': True}[X]
def grow(X, N, rng):
    """random chain with new dots numbered as they come; end inserts favoured"""
    o, E, G = [0, 1], [(0, 1)], [[0, 1]]; pend = rng.random()
    while len(o) < N:
        m = len(o); c = m; opts = []
        for s in range(m+1):
            for p in o:
                q = o[:s]+[c]+o[s:]
                if abs(q.index(p)-s) and graceful(q, E+[(p, c)]): opts.append((q, [(p, c)], [c]))
        if X != 'T' and m+2 <= N and rng.random() < .6:
            two = []
            for s in range(m+2):
                for t in range(s+1, m+2):
                    q = o[:s]+[c]+o[s:t-1]+[c+1]+o[t-1:]; L = {l for l, _, _ in lens(q, E)}
                    if len(L) < m-1: continue
                    e = [l for l in range(1, m+2) if l not in L]
                    for a, b in (e, e[::-1]):
                        for i in (s-a, s+a):
                            for j in (t-b, t+b):
                                if 0 <= i < m+2 and 0 <= j < m+2 and i not in (s, t) and j not in (s, t):
                                    F = [(q[i], c), (q[j], c+1)]
                                    if legal(q, E+F, [c, c+1], X): two.append((q, F, [c, c+1]))
            if two: opts = two
        ends = [z for z in opts if z[0][0] in z[2] or z[0][-1] in z[2]]
        q, F, g = rng.choice(ends if ends and rng.random() < pend else opts); o = q; E = E+F; G.append(g)
    return o, E, G
def restrict(L, S): return [x for x in L if x in S]
def fix(L, G, u):
    """u is an end of L restricted to the dots of G; a chain to that line from an edge at u, u on its end throughout"""
    i = next(k for k, g in enumerate(G) if u in g)
    if i == 0: return G
    return raise_(L, G, i, u)
def raise_(L, G, i, v):
    S = {x for g in G[:i] for x in g}; K = restrict(L, S); o = restrict(L, S | {v})
    u = o[-1] if o[0] == v else o[0]; assert v in (o[0], o[-1]) and u in (K[0], K[-1])
    r = fix(L, G[:i], u); x = [z for z in r[0] if z != u]; w = [z for z in G[i] if z != v]
    return [[v, u], x] + r[1:] + ([w] if w else []) + G[i+1:]
def twoend(L, G):
    e = (L[0], L[-1]); t = [next(k for k, g in enumerate(G) if z in g) for z in e]
    if max(t) == 0: return G
    assert t[0] != t[1]                                   # never placed in the same pair
    return raise_(L, G, max(t), e[t[1] > t[0]])
def main():
    N, R, seed = map(int, sys.argv[1:4]); rng = random.Random(seed)
    for X in 'TNBA':
        st = Counter()
        for _ in range(R):
            L, E, G = grow(X, rng.randint(4, N), rng); H = twoend(L, G); e = {L[0], L[-1]}
            assert set(H[0]) == e and sorted(sum(H, [])) == sorted(L)
            S = set(H[0]); prev = restrict(L, {*G[0]}); T = set(G[0])
            for g in G[1:]: T |= set(g); now = restrict(L, T); st['end changes, old chain'] += now[0] in g or now[-1] in g; st['old pairs'] += len(g) == 2; st['old pairs with a new end'] += len(g) == 2 and (now[0] in g or now[-1] in g)
            for g in H[1:]:
                S |= set(g); o = restrict(L, S); st['moves checked'] += 1; st['new pairs'] += len(g) == 2
                if not legal(o, E, g, X): st['ILLEGAL'] += 1
                for y in ([None] if len(g) == 1 else g):      # halfway lines too: both ends in place and joined
                    h = [z for z in o if z != y]
                    if {h[0], h[-1]} != e: st['END LOST'] += 1
            if G[-1] != H[-1]: st['last move changed'] += 1; assert set(G[-1]) & e or len(G) <= 2
            if X in 'NB': assert sorted(g for g in H if len(g) == 2 and set(g) != e) == sorted(g for g in G[1:] if len(g) == 2)
        print(X, 'chains', R, dict(st), 'illegal', st['ILLEGAL'], 'end lost', st['END LOST'])
main()
