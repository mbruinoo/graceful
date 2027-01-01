"""For each n in the count files: (1) shifts along a path of 3 or more edges that lower the count;
(2) shifts between trees where both ends carry only bare legs that lower it; (3) trees other than the path
with no shift into them from a tree with no larger count; (4) with neither that nor such a single-leaf move.
python3 far.py counts.json [...]"""
import sys, json
from trees import *
from check12 import shifts
from moves import moved

def bare(g, w, p):
    while len(g[w]) == 2:
        p, w = w, [u for u in g[w] if u != p][0]
    return len(g[w]) == 1

def main():
    N = {}
    for f in sys.argv[1:]:
        N.update(json.load(open(f)))
    for n in sorted({len(parents(s)) + 1 for s in N}):
        if n < 7:
            continue
        T = [s for s in N if len(parents(s)) + 1 == n]
        far = farlow = both = bothlow = strict = 0; good = set(); one = {}; every = {}
        for s in T:
            g = tree(s)
            for x, y, h in shifts(g):
                t = canon(h)
                if t == s:
                    continue
                prev, d = {x: None}, [x]
                for v in d:
                    for u in g[v]:
                        if u not in prev:
                            prev[u] = v; d.append(u)
                P = [y]
                while P[-1] != x:
                    P.append(prev[P[-1]])
                low = N[t] < N[s]
                if not low:
                    good.add(t)
                mv = [w for w in g[y] if w != P[1]]
                own = [w for w in g[x] if w != P[-2]]
                every[s, t] = low
                if (len(mv) == 1 and bare(g, mv[0], y)) or (len(own) == 1 and bare(g, own[0], x)):
                    one[s, t] = low
                if len(P) - 1 >= 3:
                    far += 1; farlow += low; strict += N[t] > N[s]
                if all(bare(g, w, y) for w in g[y] if w != P[1]) and all(bare(g, w, x) for w in g[x] if w != P[-2]):
                    both += 1; bothlow += low
        print("n=%d pairs of trees joined by a shift %d, count lower in %d; of the pairs that move one bare leg %d, lower in %d"
              % (n, len(every), sum(every.values()), len(one), sum(one.values())))
        stuck = [t for t in T if t != path(n) and t not in good]
        neither = []
        for t in stuck:
            g = tree(t)
            ok = False
            for v in range(n):
                if len(g[v]) == 1:
                    for z in range(n):
                        if z != v and z != g[v][0]:
                            u = canon(moved(g, v, z))
                            ok = ok or (u != t and N[u] <= N[t])
            if not ok:
                neither.append(t)
        print("n=%d trees %d least %d path %d | d>=3: %d shifts, %d lower, %d strictly raise | both ends bare: %d, %d lower | stuck by shifts %d, by both moves %d %s"
              % (n, len(T), min(N[t] for t in T), N[path(n)], far, farlow, strict, both, bothlow, len(stuck), len(neither), stuck[:3]), flush=True)

if __name__ == "__main__":
    main()
