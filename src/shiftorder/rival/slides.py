"""python3 slides.py <dir with l7, l8, ...> : one slide = one arc moved, same length.  Path labellings (P) to three-legged ones (S), sets of arcs.
Prints slides out per P, share of S with a way back, ways back (mean over those that have one, and largest), sets within two slides,
and what the average three-legged tree needs to beat the path: S/P >= (n-2)(n-3)/6.  Also the slides from P to D (legs 1, 1, rest) and the best matching."""
import sys
def go(d, n):
    K = {}
    for l in open(f"{d}/l{n}"):
        v = tuple(map(int, l.split())); K[v[3:]] = v[:3]
    L = [n - 1 - i for i in range(n - 1)]
    def nb(X):
        for i, l in enumerate(L):
            for s in range(n - l):
                if s != X[i]:
                    Y = X[:i] + (s,) + X[i + 1:]
                    if Y in K: yield Y
    P = [X for X in K if K[X][0] == 0]; back, two, D = {}, {}, {}; N = {}
    def g(X):
        if X not in N: N[X] = list(nb(X))
        return N[X]
    for X in P:
        for Y in g(X):
            if K[Y][0]: back[Y] = back.get(Y, 0) + 1
        D[X] = [Y for Y in g(X) if K[Y][1] == 1]
    for X in P:
        for Y in {Z for W in g(X) for Z in g(W) if K[Z][0]}: two[Y] = two.get(Y, 0) + 1
    m = {}
    def aug(X, seen):
        for Y in D[X]:
            if Y not in seen:
                seen.add(Y)
                if Y not in m or aug(m[Y], seen): m[Y] = X; return True
        return False
    sys.setrecursionlimit(10**5); mt = sum(aug(X, set()) for X in P); p = len(P); S = len(K) - p; F = sum(back.values())
    print("n=%d P %d S/P %.2f needed %.2f | one slide: out per P %.2f (/n %.3f), reached/P %.2f, share of S %.3f, ways back mean %.2f max %d | two slides: reached/P %.2f, share of S %.2f, pairs/P %.1f, P's near one S mean %.1f max %d | P to D: P with none %d, matched %d" % (
        n, p, S / p, (n - 2) * (n - 3) / 6, F / p, F / p / n, len(back) / p, len(back) / S, F / len(back), max(back.values()), len(two) / p, len(two) / S, sum(two.values()) / p, sum(two.values()) / len(two), max(two.values()), sum(not D[X] for X in P), mt), flush=True)
for n in range(7, 15): go(sys.argv[1], n)
