#!/usr/bin/env python3
"""Random trees with a leaf s at distance two from v: does stripping units, groups at v and branches at p end at a complete kernel?
Written from the definitions, without the lists V, P of coverage.py.   python3 reduce_test.py ROWS ROUNDS"""
import sys, random, collections
from coverage import *
rnd = random.Random(7)
def strip(l, g):
    """l leaves and g legs at one node: take off leaf+leaf, leaf+leg, three legs"""
    l %= 2
    if l and g: return strip(0, g-1)
    return '1' if l else ['', 'P', '2'][g % 3]
def content(kids, u, skip=()):
    l = g = 0; last = set()
    for w in kids[u]:
        if w in skip: continue
        c, _ = content(kids, w)
        if c == '': l += 1
        elif c == '1': g += 1
        else: last.add('d' if c == 'P' else 'e')                         # path of three, node with two legs: units
    c = strip(l, g)
    if c == '':
        if l >= 2: last.add('a')
        if l and g: last.add('b')
        if g >= 3: last.add('c')
    return c, last
def options(heads, keep):
    """heads at v: list of (content, possible last units).  Number of leaves and the irreducible lists; keep = a branch that is not a leaf must stay"""
    m = sum(c == '' for c, _ in heads); n = collections.Counter(c for c, _ in heads if c); out = set()
    G = [{'1': 4}, {'P': 3}, {'2': 2}, {'1': 1, 'P': 2}, {'2': 1, 'P': 1}, {'1': 3, 'P': 1}, {'1': 3, '2': 1}]
    def go(n, m):
        k = ''.join('1'*n['1']+'P'*n['P']+'2'*n['2']); hit = False
        for g in G:
            if all(n[a] >= b for a, b in g.items()):
                hit = True; r = collections.Counter(n); r.subtract(g); q = sum(g.values())
                if keep and not sum(r.values()): out.add((k, m))
                go(r, m+q)
        if not hit and (k or not keep): out.add((k, m))
    go(n, m)
    if keep:
        for c, last in heads:
            if c == '':
                for x in last: out.add((x, m-1+sum(n.values())))
    return out
def rtree(n, bias):
    par = [None]
    for i in range(1, n): par.append(rnd.randrange(max(0, i-bias), i) if rnd.random() < .7 else rnd.randrange(i))
    return par
if __name__ == '__main__':
    load([sys.argv[1]]); st = collections.Counter(); ex = {}
    for _ in range(int(sys.argv[2])):
        n = rnd.randrange(5, 40); par = rtree(n, rnd.randrange(1, 9)); kids = [[w for w in range(n) if par[w] == u] for u in range(n)]
        for v in range(1, n):
            qs = [v]
            while qs[0]: qs.insert(0, par[qs[0]])
            L = len(qs)-1
            if L not in (2, 3): continue
            lv = sum(not kids[w] for w in kids[v]); cand = [(qs[-2], w) for w in kids[qs[-2]] if w != v and not kids[w]]+[(c, w) for c in kids[v] for w in kids[c] if not kids[w]]
            if not cand or lv < (1 if L == 2 else 2): continue
            done = False; two = False
            for c, s in cand:
                R = content(kids, c, (v, s))[0]; H = content(kids, qs[-2], (v,))[0]; C = content(kids, qs[1], (qs[2],))[0] if L == 3 else None
                heads = [content(kids, w) for w in kids[v] if w != c]; pb = [content(kids, w) for w in kids[0] if w != qs[1]]
                far = any(x or last for x, last in heads) or any(x or last for x, last in pb)
                if L == 3 and not far: continue
                two = True
                for V, m in options(heads, False)|(options(heads, True) if L == 3 else set()):
                    Ps = [()] if V or L == 2 else [(y,) for x, last in pb for y in ([x] if x else last)]
                    for P in Ps:
                        mk = lambda p: kernelq(p, R, list(V), m, P) if c == qs[-2] else kernel(p, H, tuple(V)+('',)*m, P, R)
                        if ok(mk(())) if L == 2 else (ok(mk(('',)), allC=True) or ok(mk((C,)))): done = True
                    if done: break
                if done: break
            if not two: continue
            even = all(len(kids[u]) % 2 == 0 for u in range(n) if u not in (0, v))
            st[L, 'complete' if done else 'left', 'all even' if even else 'some odd'] += 1
            if not done and not even: ex[n] = (par, v)
    print(dict(st)); print('smallest left with an odd node:', ex[min(ex)] if ex else None)
