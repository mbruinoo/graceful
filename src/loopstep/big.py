# big.py n count [seed]: random graceful lines of random trees on n nodes, taken down to the star by the two-bracket step; every line on the way re-checked from the definition (lengths 1..N once each, connected, deg v up, at most 2 brackets changed).
import random, sys
def gen(n, R):
    while 1:
        c = list(range(n)); E = {}
        for d in range(n - 1, 0, -1):
            o = [x for x in range(n - d) if c[x] != c[x + d]]
            if not o: break
            x = R.choice(o); a, b = c[x], c[x + d]; c = [a if t == b else t for t in c]; E[d] = x
        else: return E
def parents(E, n):
    A = [[] for _ in range(n)]
    for d, x in E.items(): A[x].append(x + d); A[x + d].append(x)
    p = [None] * n; p[0] = -1; q = [0]
    for u in q:
        for w in A[u]:
            if p[w] is None: p[w] = u; q.append(w)
    return p if len(q) == n else None
def step(E, p, n):
    mu = next(c for c in range(1, n) if p[c]); at = {abs(c - p[c]): c for c in range(1, n)}; a = at[mu]; x = at[a]
    def under(q):
        while q > 0 and q != x: q = p[q]
        return q == x
    F = dict(E); F[a] = 0
    if not under(a): m = next(c for c in range(1, n) if under(c)); F[mu] = m - mu
    return F
if __name__ == "__main__":
    n, k = int(sys.argv[1]), int(sys.argv[2]); R = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 1); worst = 0; two = tot = 0
    for _ in range(k):
        E = gen(n, R); p = parents(E, n); d0 = p.count(0); s = 0
        while p.count(0) < n - 1:
            F = step(E, p, n); q = parents(F, n); ch = sum(E[d] != F[d] for d in E)
            assert q and sorted(F) == list(range(1, n)) and all(0 <= F[d] and F[d] + d < n for d in F) and q.count(0) > p.count(0) and ch <= 2
            E, p = F, q; s += 1; two += ch == 2; tot += 1
        worst = max(worst, s - (n - 1 - d0))
    print("n %d: %d lines to the star, all steps right; %d steps, two brackets in %.0f %%; steps minus (N - deg v) at most %d" % (n, k, tot, 100 * two / max(tot, 1), worst))
