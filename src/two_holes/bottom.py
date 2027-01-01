"""bottom.py PMAX: two-hole requests (P, v, w1, t1, w2, t2) that no cut reduces. A cut takes a union S of branches at a node
w, away from v (s edges), S holding w1 or w2 (or w = that node); the hole(s) it takes are solved inside S, and the rest P'
gets one hole of size s + (sizes taken) at w in their place. (A cut taking no hole would give P' three holes.)
Admissible: both parts smaller; a part with q edges and hole sizes a[,b] needs q >= sum of sizes, and for two holes at
different nodes q >= a*b - max(a,b) (no two strides otherwise). Prints share of requests with no cut, by p."""
import sys, itertools
import networkx as nx
def ok(q, sizes, distinct=True):
    if q < sum(sizes): return False
    if len(sizes) == 2 and distinct and q < sizes[0] * sizes[1] - max(sizes): return False
    return True
def cuts(A, p, v, par, sub):
    for w in A:
        kids = [y for y in A[w] if y != par[w]]
        for r in range(1, len(kids) + 1):
            for S in itertools.combinations(kids, r):
                s = sum(len(sub[y]) for y in S)
                if 0 < s < p: yield w, s, set().union(*[sub[y] for y in S])
def reducible(C, p, hs):
    for w, s, D in C:
        inside = [i for i, (x, t) in enumerate(hs) if x in D or x == w]
        for r in range(1, len(inside) + 1):
            for A in itertools.combinations(inside, r):
                tA = sum(hs[i][1] for i in A); rest = [hs[i] for i in range(len(hs)) if i not in A]
                Ssizes = [hs[i][1] for i in A]; Sd = len(A) == 2 and hs[A[0]][0] != hs[A[1]][0]
                if not ok(s, Ssizes, Sd): continue
                new = [s + tA] + [t for x, t in rest]
                if ok(p - s, new, not rest or rest[0][0] != w): return True
    return False
def main():
    PMAX = int(sys.argv[1]); sizes = ((1, 1), (1, 2), (2, 2), (1, 3), (3, 3))
    print("p | pairs (P,v) | " + " | ".join("%d,%d" % s for s in sizes))
    for p in range(6, PMAX + 1):
        tot = [0] * len(sizes); stuck = [0] * len(sizes); pairs = 0
        for T in nx.nonisomorphic_trees(p + 1):
            A = {u: list(T[u]) for u in T}; seenv = set()
            for v in T:
                if T.degree(v) < 3: continue
                B = nx.bfs_tree(T, v); par = {v: None}
                for a, b in B.edges: par[b] = a
                sub = {u: {u} | nx.descendants(B, u) for u in T}
                name = rooted(A, v, None)
                if name in seenv: continue
                seenv.add(name); pairs += 1
                C = list(cuts(A, p, v, par, sub))
                for z, (t1, t2) in enumerate(sizes):
                    if not ok(p, [t1, t2]): continue
                    seen = set()
                    for w1 in T:
                        for w2 in T:
                            if t1 == t2 and w2 < w1: continue
                            k = rooted(A, v, None, {w1: [t1], w2: []} if w1 != w2 else {w1: [t1]}, w2, t2)
                            if k in seen: continue
                            seen.add(k); tot[z] += 1
                            if not reducible(C, p, [(w1, t1), (w2, t2)]): stuck[z] += 1
        print(p, "|", pairs, "|", " | ".join("%d of %d (%.1f%%)" % (b, a, 100 * b / a) if a else "-" for a, b in zip(tot, stuck)), flush=True)
def rooted(A, u, up, m1=None, w2=None, t2=None):
    mark = ""
    if m1 is not None:
        mark = "".join(sorted([str(x) for x in m1.get(u, [])] + ([str(t2)] if u == w2 else [])))
    return "(" + mark + "".join(sorted(rooted(A, y, u, m1, w2, t2) for y in A[u] if y != up)) + ")"
main()
