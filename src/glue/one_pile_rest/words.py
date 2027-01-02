#!/usr/bin/env python3
"""notes/zero_one_pile_rest.md: every word of contents on a way of length L, every list at v, N in twelve classes: an opening from the list of
openings.cpp, its open nodes filled by closeup (src/glue/zero_finish/closeup.cpp), the whole labelling tested from the edges (far.test).
No tables, no random choice.   usage: words.py L path_to_openings path_to_closeup [every[:offset] [Nbase [bare]]]"""
import sys, os, itertools, subprocess, time
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.path.insert(1, os.path.join(H, '..', 'one_pile'))
from far import test
from small import Closeup, fill
from build import Ask, close
SUB = {'0': [], 'l': [()], 'L': [(), ()], 'E': [(), ((), ())], 'S': [((), ())], 'P': [((),)], '2': [((),), ((),)]}
def XS():
    for X in ['1', '11', '111', 'P', '1P', '11P', 'PP', '2', '12', '112']:
        k = X.count('1')
        for s in range(k+1): yield 'l'*(k-s)+'S'*s+X[k:]
def tree(word, X):
    k = [[]]
    def add(p, t):
        k.append([]); i = len(k)-1; k[p].append(i)
        for s in t: add(i, s)
        return i
    way = [0]
    for _ in range(len(word)+1): way.append(add(way[-1], ()))
    for q, c in zip(way[1:], word):
        for t in SUB[c]: add(q, t)
    for c in X: add(way[-1], SUB[c])
    return k, way
class Openings:
    def __init__(s, exe): s.p = subprocess.Popen([exe], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    def __call__(s, k, way, O, C, S, cap):
        par = [0]*len(k)
        for u, c in enumerate(k):
            for w in c: par[w] = u
        s.p.stdin.write(f"{len(k)} {way[-1]} {' '.join(map(str, par[1:]))} {' '.join(str(int(i in way)) for i in range(len(k)))} {O} {C} {S} {cap}\n"); s.p.stdin.flush(); r = []
        while (t := s.p.stdout.readline().strip()) != '.': r.append(t.split())
        return sorted(r, key=lambda t: t.count('M')), par
def finish(k, way, par, t, N, C, ask, seen):
    num = {i: (int(x) if x[0] != 'T' else N-int(x[1:])) for i, x in enumerate(t) if x != 'M'}
    heads = [u for u in num if any(w not in num for w in k[u])]
    if any(num[u] <= 0 for u in heads if u): return None          # open nodes only at top or small numbers
    # the same heads with the same open branches were tried already (and the same debt)
    shp = lambda u: tuple(sorted(shp(w) for w in k[u])); deb = tuple(sorted(x for x in num.values() if 0 < x < N/2)); sl = tuple(sorted(abs(num[w]-num[par[w]]) for w in num if w and par[w] in num and abs(num[w]-num[par[w]]) < N/2))
    key = (tuple(sorted((num[u], tuple(sorted(shp(w) for w in k[u] if w not in num))) for u in heads)), deb, sl)
    if key in seen: return None
    seen.add(key)
    def under(hs):
        o = [w for u in hs for w in k[u] if w not in num]
        for u in o: o += k[u]
        return o
    al = list(num); pd = {w: par[w] for w in range(1, len(k))}
    for m in range(0, 3):
        for S in itertools.combinations(heads, m):
            if m < len(heads) and deb == sl and m: continue
            g = under(S)
            if len(g) > 8: continue
            f = fill(C, num, pd, al+g, N)
            if f is None: continue
            r = close(k, [(num[u], [w for w in k[u] if w not in num]) for u in heads if u not in S], set(f.values()), ask, N+1)
            if r is None: continue
            f.update(r)
            if len(f) == len(k) and test(k, f, way, N): return f
    if 2 < len(heads) and len(under(heads)) <= 8:
        f = fill(C, num, pd, al+under(heads), N)
        if f and test(k, f, way, N): return f
    return None
if __name__ == '__main__':
    L = int(sys.argv[1]); op = Openings(sys.argv[2]); C = Closeup(sys.argv[3]); ask = Ask(sys.argv[3]); ev, off = map(int, (sys.argv[4]+":0").split(":")[:2]) if len(sys.argv) > 4 else (1, 0)
    base = int(sys.argv[5]) if len(sys.argv) > 5 else 1200000; tk = '0' if len(sys.argv) > 6 else '0lLESP2'
    n = tot = ok = 0; left = []; t0 = time.time(); words = 0
    for X in XS():
        for w in itertools.product(tk, repeat=L-1):
            n += 1
            if n % ev != off % ev: continue
            words += 1; k, way = tree(w, X); todo = set(range(12)); tot += 12; seen = {r: set() for r in todo}
            for O, c, S, cap in [(3, 7, 4, 300), (3, 9, 4, 4000), (4, 10, 5, 40000)]:
                if not todo: break
                T, par = op(k, way, O, max(c, L+3), S, cap)
                for t in T:
                    for r in sorted(todo):
                        if finish(k, way, par, t, base+r, C, ask, seen[r]): todo.discard(r)
                    if not todo: break
            ok += 12-len(todo)
            if todo: left.append((''.join(w), X, sorted(todo))); print('  left', *left[-1], flush=True)
    print(f'L = {L}: {words} words, {tot} cases, filled and tested {ok}, left {tot-ok}   ({time.time()-t0:.0f} s)')
