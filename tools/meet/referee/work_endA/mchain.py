"""Referee end_A. Labelled brute force, one tree T at a time: (b) the fixed-end lemma with real vertex names, and (c) the
end changes and the heavy role along complete M-chains. Shares no code with src/whyend.
Moves: any slot, any missing neighbour of a placed dot, accepted when the line is graceful. Pairs classified by hand.
usage: python3 mchain.py lemma|M NMIN NMAX [PART PARTS]   (PART of PARTS: only every PARTS-th tree, for parallel runs)"""
import sys, networkx as nx
from itertools import combinations
from collections import defaultdict
def graceful(L, A):
    p = {v: i for i, v in enumerate(L)}; s = set()
    for v in L:
        for y in A[v]:
            if y in p and p[y] > p[v]:
                d = p[y] - p[v]
                if d in s: return False
                s.add(d)
    return len(s) == len(L) - 1
def lens(L, A):
    p = {v: i for i, v in enumerate(L)}; return sorted(p[y] - p[v] for v in L for y in A[v] if y in p and p[y] > p[v])
def pairflags(F, x, y, A):
    """x, y the two new leaves. 1 near-miss, 2 one-band, 4 graceful halfway (some order)"""
    f = 0; p = {v: i for i, v in enumerate(F)}
    for a, b in ((x, y), (y, x)):                 # a first, b second
        H = [v for v in F if v != b]; h = {v: i for i, v in enumerate(H)}; l = lens(H, A); r = set(range(1, len(H)))
        if any(q not in r for q in l): continue
        miss = r - set(l); dup = len(l) - len(set(l))
        if not miss: f |= 4
        elif len(miss) == 1 and dup == 1:
            f |= 2; D = next(q for q in l if l.count(q) == 2); M = miss.pop()
            la = next(abs(h[a] - h[c]) for c in A[a] if c in h); lb = next(abs(p[b] - p[c]) for c in A[b] if c in p)
            if M == D + 1 and la == D and lb == D + 2: f |= 1
    return f
OK = {'T': lambda f: False, 'N': lambda f: f & 1, 'B': lambda f: f & 3, 'A': lambda f: True}
class Tree:
    def __init__(s, G):
        s.n = len(G); s.A = {v: sorted(G[v]) for v in G}; s.mv = {}; s.br = {}
    def branch(s, v, c):                          # size of the branch at v through c
        k = (v, c)
        if k not in s.br: s.br[k] = 1 + sum(s.branch(c, y) for y in s.A[c] if y != v)
        return s.br[k]
    def dem(s, L):
        S = set(L); return [sum(s.branch(v, c) for c in s.A[v] if c not in S) for v in L]
    def M(s, L):
        d = s.dem(L); return max(d) in (d[0], d[-1])
    def moves(s, L):
        if L in s.mv: return s.mv[L]
        A = s.A; S = set(L); w = [c for v in L for c in A[v] if c not in S]; out = []
        for c in w:
            for g in range(len(L) + 1):
                F = L[:g] + (c,) + L[g:]
                if graceful(F, A): out.append((F, (c,), 0))
        for c, e in combinations(w, 2):
            for g in range(len(L) + 1):
                H = L[:g] + (c,) + L[g:]
                for g2 in range(len(H) + 1):
                    F = H[:g2] + (e,) + H[g2:]
                    if graceful(F, A): out.append((F, (c, e), pairflags(F, c, e, A)))
        s.mv[L] = out; return out
def reach(t, X, start, pin=None, rule=None):
    seen = set(start); st = list(start)
    while st:
        L = st.pop()
        for F, new, f in t.moves(L):
            if len(new) == 2 and not OK[X](f): continue
            if pin is not None and F[0] != pin: continue
            if rule and not rule(F): continue
            if F not in seen: seen.add(F); st.append(F)
    return seen
PART, PARTS = (int(sys.argv[4]), int(sys.argv[5])) if len(sys.argv) > 5 else (0, 1)
def trees(n): return [G for i, G in enumerate(nx.nonisomorphic_trees(n)) if i % PARTS == PART]
def lemma(nmin, nmax):
    for n in range(nmin, nmax + 1):
        cnt = defaultdict(int); bad = 0; nt = 0
        for G in trees(n):
            t = Tree(G); nt += 1; E = [(u, v) for u in t.A for v in t.A[u]]
            for X in 'TNBA':
                free = {L for L in reach(t, X, E) if len(L) == n}; cnt[X] += len(free)
                for v in t.A:
                    fix = {L for L in reach(t, X, [(v, u) for u in t.A[v]], pin=v) if len(L) == n}
                    if fix != {L for L in free if L[0] == v}: bad += 1
        print(f'lemma n={n} trees {nt} full lines {dict(cnt)} (tree, class, v) with different sets: {bad}', flush=True)
def mstudy(nmin, nmax):
    # class 'A' as the search tool eg.cpp has it (any pair); 'A-' = lines.cpp (pairs with a graceful halfway line left out)
    ex = {}
    for n in range(nmin, nmax + 1):
        tot = defaultdict(int)
        for G in trees(n):
            t = Tree(G); E = [(u, v) for u in t.A for v in t.A[u] if t.M((u, v))]
            for X in ('T', 'N', 'B', 'A-', 'A'):
                ok = lambda new, f: len(new) == 1 or (OK[X[0]](f) and not (X == 'A-' and f & 4))
                live = {}
                def alive(L):
                    if len(L) == n: return True
                    if L not in live: live[L] = any(ok(new, f) and t.M(F) and alive(F) for F, new, f in t.moves(L))
                    return live[L]
                seen = set((L, None) for L in E if alive(L)); st = list(seen)          # state: line, newer end (None: start edge)
                while st:
                    L, nw = st.pop(); d = t.dem(L); mx = max(d)
                    for F, new, f in t.moves(L):
                        if not ok(new, f) or not t.M(F) or not alive(F): continue
                        d2 = t.dem(F); nn = nw
                        if F[0] != L[0] or F[-1] != L[-1]:
                            left = F[0] != L[0]; c = F[0] if left else F[-1]; u = F[-1] if left else F[0]; dx = d[0] if left else d[-1]; nn = c
                            tot[X, 'end changes'] += 1; tot[X, 'end changes by a pair'] += len(new) == 2
                            if c not in t.A[u] or u not in L: tot[X, 'BAD not a child of the old opposite end'] += 1
                            if len(new) == 2:     # repair: y (the other leaf) first, then c. Middle line graceful, in rule M, u strictly heaviest?
                                H = tuple(q for q in F if q != c); dh = t.dem(H); du = dh[H.index(u)]
                                good = graceful(H, t.A) and t.M(H) and du > max([a for q, a in zip(H, dh) if q != u])
                                tot[X, 'end pairs split y first: ' + ('ok' if good else 'BAD')] += 1
                            if dx == mx and d.count(mx) == 1: tot[X, 'covered dot had strictly the largest demand'] += 1; ex.setdefault((X, 'covered strictly'), (n, sorted(G.edges), L, d, F, d2))
                            if dx == mx: tot[X, 'covered dot had the largest demand'] += 1; ex.setdefault((X, 'covered'), (n, sorted(G.edges), L, d, F, d2))
                        elif n > len(F):
                            i = d.index(mx); j = d2.index(max(d2))
                            if d.count(mx) == 1 and d2.count(max(d2)) == 1 and L[i] != F[j]:
                                tot[X, 'unique heavy end changes, same two ends'] += 1; ex.setdefault((X, 'swap'), (n, sorted(G.edges), L, d, F, d2))
                                if L[i] == nw: tot[X, '   of these from child to parent'] += 1; ex.setdefault((X, 'child to parent'), (n, sorted(G.edges), L, d, F, d2))
                        if (F, nn) not in seen: seen.add((F, nn)); st.append((F, nn))
        print('M-chains n =', n); [print('   ', k[0], k[1], v) for k, v in sorted(tot.items()) if v]
        sys.stdout.flush()
    for k, v in ex.items(): print('smallest', *k, '| n, edges, line, demands, next line, demands:', *v)
if __name__ == '__main__': (lemma if sys.argv[1] == 'lemma' else mstudy)(int(sys.argv[2]), int(sys.argv[3]))
