"""python3 near.py N : S = leg of 2 nodes.  For every rooted tree T (3..N nodes) and every labelling f of T with 0 on the root: the labelling g of T with the
leg that keeps the most numbers of f (T's nodes only).  Prints how many of T's numbers change, and how the changes look for the best ones.
Also: Z(T+leg) against Z(T) and Z_1(T)."""
import sys
from collections import Counter
def trees(n, memo={}):
    if n == 1: return [()]
    if n not in memo:
        o = set()
        for k in range(1, n):
            for limb in trees(k):
                for rest in trees(n - k): o.add(tuple(sorted(rest + (limb,))))
        memo[n] = sorted(o)
    return memo[n]
def parents(t):
    p = []
    def walk(s, q):
        i = len(p); p.append(q)
        for c in s: walk(c, i)
    walk(t, -1); return p
def labs(par, root, top):      # root on `root` (<= 0), others on 1..top, lengths 1..top; the nodes come in the order of par
    n = len(par); f = [root] + [0] * (n - 1); out = []
    def rec(i, used, lens):
        if i == n: out.append(tuple(f)); return
        q = f[par[i]]
        for x in range(1, top + 1):
            d = abs(x - q)
            if d <= top and not used >> x & 1 and not lens >> d & 1: f[i] = x; rec(i + 1, used | 1 << x, lens | 1 << d)
    rec(1, 0, 0); return out
if __name__ == "__main__":
    for n in range(3, int(sys.argv[1]) + 1):
        C, S, low, below = Counter(), Counter(), 0, 0
        for t in trees(n):
            p = parents(t); F = labs(p, 0, n - 1); G = labs(p + [0, n], 0, n + 1); H = labs(p, -1, n - 1)
            if F and len(G) < len(F): below += 1
            if F and len(H) < len(F): low += 1
            for f in F:
                if not G: C["none"] += 1; continue
                b = min(G, key=lambda g: sum(x != y for x, y in zip(f, g))); k = sum(x != y for x, y in zip(f, b)); C[k] += 1
                S[tuple(sorted(Counter(y - x for x, y in zip(f, b) if x != y).items())), b[n] - (n + 1), b[n + 1]] += 1
        print(n, "fewest changed numbers:", sorted(C.items(), key=str), "| trees with Z(T+leg) < Z(T):", below, "| Z_1 < Z:", low, "of", len(trees(n)))
        print("    most common (shifts of changed numbers), p - top, q:", S.most_common(5))
