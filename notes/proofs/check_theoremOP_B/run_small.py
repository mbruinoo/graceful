"""every rest with at most n nodes (p counted, no leaf at p), every v != p that is no leaf or is next to p.
   Theorem 1: as it is. Theorem 2: with as many bare paths of 4 nodes hung at p as there are top nodes (the Corollary).
   N = H*s + r for r in a list of classes. First admissible value everywhere."""
import sys, time
from functools import lru_cache
from build import *


@lru_cache(None)
def trees(n):
    """rooted trees with n nodes as sorted tuples"""
    if n == 1: return [()]
    return sorted(set(forests(n-1, n-1)))

@lru_cache(None)
def forests(n, m):
    if n == 0: return [()]
    out = []
    for k in range(min(n, m), 0, -1):
        for t in trees(k):
            for f in forests(n-k, k):
                out.append(tuple(sorted((t,) + f)))
    return sorted(set(out))

def expand(t):
    ch = {0: []}; todo = [(0, t)]
    for n, x in todo:
        for c in x: k = len(ch); ch[k] = []; ch[n].append(k); todo.append((k, c))
    return ch

def classes(ch, n):
    """one node v of each kind (same tree seen from p with v marked)"""
    par = {c: a for a in ch for c in ch[a]}
    def code(x, v): return (x == v,) + tuple(sorted(code(c, v) for c in ch[x]))
    seen = {}
    for v in par: seen.setdefault(code(0, v), v)
    return list(seen.values()), par

if __name__ == '__main__':
    n1, n2 = int(sys.argv[1]), int(sys.argv[2]); t0 = time.time()
    done, st = Counter(), Counter()
    for n in range(2, max(n1, n2)+1):
        for t in trees(n):
            ch = expand(t); vs, par = classes(ch, n)
            pl = [c for c in ch[0] if not ch[c]]
            for v in vs:
                near = par[v] == 0
                if [c for c in pl if c != v]: continue
                if near and n <= n1:
                    for r in range(12 if n <= 8 else 4):
                        try: val, a = solve(ch, 0, v, H*n + r, n); st += a; done['T1'] += 1
                        except Exc: done['T1, the exception'] += 1
                elif not near and ch[v] and n <= n2:
                    c2 = {a: list(b) for a, b in ch.items()}
                    tops = 1; x = v; way = [v]
                    while par[x] != 0: x = par[x]; way.append(x)
                    way.reverse()
                    for q in way[1::2]: tops += len(ch[q])
                    for i in range(tops):
                        a = 0
                        for j in range(4): k = len(c2); c2[k] = []; c2[a].append(k); a = k
                    for r in range(12 if n <= 7 else 3):
                        val, a = solve(c2, 0, v, H*len(c2) + r, len(c2)); st += a; done['T2'] += 1
    print(dict(done), f'{time.time()-t0:.0f}s')
    R = sorted((k for k in st if k[0] == 'R'), key=lambda k: int(k[1:]))
    print('rows used:', len(R), ' '.join(R))
    for k in sorted(st):
        if k[0] != 'R': print('   ', k, st[k])
