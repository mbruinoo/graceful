"""parity.py N: item 1. Every tree S, every leaf x of it (node q), every other node p, every graceful labelling L of S and L' of T = S - xq + xp (nodes named).
Checks: the number of nodes of even degree in T whose number changes PARITY is = L(p) - L(q) mod 2 (sharper than the rule). Reports the smallest odd move repaired by moving leaves of S only."""
import sys, itertools, networkx as nx
def labellings(n, E):
    ad = [[] for _ in range(n)]
    for a, b in E: ad[a].append(b); ad[b].append(a)
    order = [0]
    for v in order: order += [w for w in ad[v] if w not in order]
    par = {w: v for v in order for w in ad[v] if order.index(w) > order.index(v)}
    out = []; f = [-1] * n
    def go(i, used, lens):
        if i == n: out.append(tuple(f)); return
        v = order[i]
        for z in range(n):
            if used >> z & 1: continue
            if i:
                k = abs(z - f[par[v]])
                if lens >> k & 1: continue
            else: k = 0
            f[v] = z; go(i + 1, used | 1 << z, lens | (1 << k if i else 0)); f[v] = -1
    go(0, 0, 0); return out
first = None
for n in range(3, int(sys.argv[1]) + 1):
    memo = {}; pairs = odd = bad = leafonly = 0
    def lab(E):
        k = tuple(sorted(tuple(sorted(e)) for e in E))
        if k not in memo: memo[k] = labellings(n, k)
        return memo[k]
    for S in nx.nonisomorphic_trees(n):
        LS = lab(S.edges)
        for x in S:
            if S.degree(x) > 1: continue
            q = next(iter(S[x]))
            for p in S:
                if p in (x, q): continue
                T = S.copy(); T.remove_edge(x, q); T.add_edge(x, p); LT = lab(T.edges)
                ev = [v for v in T if T.degree(v) % 2 == 0]; inner = [v for v in S if S.degree(v) > 1]
                for L in LS:
                    o = (L[p] - L[q]) % 2
                    for M in LT:
                        pairs += 1; odd += o
                        if sum((L[v] - M[v]) % 2 for v in ev) % 2 != o: bad += 1
                        if o and all(L[v] == M[v] for v in inner):
                            leafonly += 1; assert S.degree(p) == 1 and L[p] != M[p]
                            if not first: first = (n, sorted(S.edges), "x,q,p", x, q, p, "L", L, "L'", M)
    print(f"n={n}: pairs (L, L') {pairs}, odd {odd}, rule broken {bad}; odd moves repaired by leaves of S only {leafonly} (p a leaf each time)", flush=True)
print("smallest:", first)
