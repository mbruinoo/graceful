#!/usr/bin/env python3
"""Theorem 2 of notes/zero_one_pile.md on real random trees: v at distance L >= 2 from p.  p = 0; the way p = q0, q1, ..., qL = v goes
bottom, top, bottom, ...; every other child of a bottom node is on a top number; branches of top nodes are closed (close.Closer);
what a top node cannot close is one single z, and a spare absorber in a branch of p takes it.  N = number of edges, any residue.
Test from the edges alone: numbers distinct, v smallest or largest, span N, and after the pile has taken the free numbers every length once."""
import random, sys
from close import Closer, Clash, Fail
def absorbers(k, root):
    """(u, m, w): w odd, nothing odd below it, m its parent, u the parent of m; one w for each m"""
    par = {}; o = [root]
    for x in o:
        for y in k[x]: par[y] = x; o.append(y)
    odd = {}
    for x in reversed(o): odd[x] = len(k[x]) % 2 == 1 or any(odd[y] for y in k[x])
    out = {}
    for w in o:
        if len(k[w]) % 2 and not any(odd[y] for y in k[w]) and w != root and par[w] != root: out.setdefault(par[w], (par[par[w]], par[w], w))
    sel = []; U = set(); M = set()
    for u, m, w in out.values():          # no node may be the m of one and the u of another
        if u not in M and m not in U: sel.append((u, m, w)); U.add(u); M.add(m)
    return sel
class Far(Closer):
    def put(s, u, x):
        if x == 0 or x in s.used or (x < 0 and not s.opening): raise Clash(f'node {u}')
        s.f[u] = x; s.used.add(x)
    def build(s, way, N, scale):
        k = s.k; L = len(way)-1; s.opening = True; onway = set(way); s.later = []
        tops = []; low = 0; s.f[0] = 0; s.used.add(0)
        for i, q in enumerate(way):          # order of the top numbers
            if i % 2 == 0:
                if i: low += 1; s.put(q, -low)
                B = [b for b in k[q] if b not in onway]
                if i: s.rnd.shuffle(B); tops += B
                if i < L: tops.append(way[i+1])
        r = low; t = len(tops)
        for j, x in enumerate(tops): s.put(x, N-r-t+1+j)
        s.opening = False; pb = [b for b in k[0] if b not in onway]; ab = {b: absorbers(k, b) for b in pb}; free = [(b, a) for b in pb for a in ab[b]]; s.rnd.shuffle(free); need = 0
        hooks = {}
        for x in tops:
            g = s.f[x]; S = [b for b in k[x] if b not in onway]; D, A, B, E = s.sort(S)
            # bring the content to one leaf-like child, one leg, or two legs
            for e in E: s.unit(g, e)
            while len(A) > 1: s.pair1(g, A.pop(), A.pop())
            while A and B: s.leafleg(g, A.pop(), B.pop())
            while len(B) > 2: s.threelegs(g, B.pop(), B.pop(), B.pop())
            if D: s.close(g, D+A+B); continue
            if not A and not B: continue
            need += 1
            if not free: raise Fail('not enough absorbers')
            b, a = free.pop(); G = g
            if A: z = s.pick2(g//20, g//10, 0); lam = A[0]; s.put(lam, z); todo = [lam]; halves = []
            elif len(B) == 1:
                z = s.pick2(g//20, g//10, 0); c, rest = s.legkid(B[0]); s.put(B[0], z); s.put(c, z//2); s.zero(c); s.heads(B[0], rest); todo = []
            else:
                a1 = s.pick2(g//20, g//10, 0); c, rest = s.legkid(B[0]); s.put(B[0], a1); s.put(c, a1//2); s.zero(c); s.heads(B[0], rest)
                c, rest = s.legkid(B[1]); G = g-a1; s.put(B[1], G); z = s.pick2(G//20, G//10, 0); s.put(c, z); s.zero(c); s.heads(B[1], rest); todo = []
            for q in todo: s.zero(q) if not s.k[q] or s.pure(q) else s.heads(q, s.k[q])
            hooks.setdefault(b, []).append((a, G, z))
        s.need = need
        for b in pb:
            todo = {}
            for (u, m, w), G, z in hooks.get(b, []): todo.setdefault(u, []).append((m, w, G, z))
            s.multi = getattr(s, 'multi', {}); s.multi.update(todo)
        for b in pb: s.put(b, s.pick2(scale, 2*scale, 0)); s.zero(b); s.run_later()
    def zero(s, u, skip=()):
        for m, w, G, z in getattr(s, 'multi', {}).pop(u, []):
            U = s.f[u]; l = s.k[w][0]; s.put(m, z+U); s.put(w, G-z); s.put(l, G-2*z-U)
            s.later.append(lambda m=m, w=w, l=l: (s.zero(m), s.heads(w, s.k[w][1:]), s.heads(l, s.k[l])))
        super().zero(u, skip)
def test(k, f, way, N):
    n = len(k); E = [abs(f[u]-f[w]) for u in range(n) for w in k[u]]; X = list(f.values()); lo, hi = min(X), max(X); v = f[way[-1]]
    if len(f) != n or len(set(X)) < n or len(set(E)) < n-1 or v not in (lo, hi): return False
    span = range(lo, lo+N+1)           # the pile takes the free numbers x of this span; its lengths are |x|
    if hi > lo+N: return False
    # free numbers are all positive, and the lengths of the tree are the numbers used in 1..lo+N and the lengths above lo+N
    return set(range(lo, 0)) <= set(X) and set(E) == {x for x in X if x > 0} | set(range(lo+N+1, N+1))
def rtree(rnd, Lmin=2):
    k = [[]]; 
    def new(p): k.append([]); k[p].append(len(k)-1); return len(k)-1
    def branch(p, size, span):
        nodes = [new(p)]
        for _ in range(size-1): nodes.append(new(rnd.choice(nodes[-span:])))
        return nodes
    L = rnd.randrange(Lmin, 8 if Lmin > 1 else 2); way = [0]
    for i in range(L): way.append(new(way[-1]))
    for q in way[1:]:
        for _ in range(rnd.choice((0, 0, 1, 1, 2, 3))): branch(q, rnd.choice((1, 1, 1, 2, 2, 3, 4, 6, 15)), rnd.choice((1, 2, 6)))
    if not k[way[-1]]: branch(way[-1], rnd.randrange(1, 6), 3)
    for _ in range(rnd.randrange(1, 6)): branch(0, rnd.randrange(5, 60), rnd.choice((2, 4, 10)))
    for u in range(1, len(k)):       # often: nearly all nodes even, the case in which heads stay open
        if u not in way and len(k[u]) % 2 and rnd.random() < .3: new(u)
    return k, way
if __name__ == '__main__':
    T = int(sys.argv[1]); rnd = random.Random(int(sys.argv[2])); ok = few = bad = used = 0; big = 0
    for it in range(T):
        k, way = rtree(rnd, int(sys.argv[3]) if len(sys.argv) > 3 else 2)
        for r in range(12):
            N = (rnd.getrandbits(4000) | 1 << 4000)//12*12+r; done = None
            for t in range(8):
                c = Far(k, rnd)
                try: c.build(way, N, 1 << 3980); done = True; break
                except Clash as e: done = str(e)
                except Fail as e: done = e; break
            if done is True: assert test(k, c.f, way, N), (k, way); ok += 1; used += c.need; big = max(big, len(k))
            elif isinstance(done, Fail) and 'absorbers' in str(done): few += 1
            else: bad += 1; print('not built', str(done)[:30], r, len(k), way)
    print('built and tested', ok, '; absorbers used', used, '; largest rest', big, '; too few absorbers', few, '; not built', bad)
