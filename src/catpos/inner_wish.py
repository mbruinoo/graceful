"""Candidate V(alpha): spine node v on ANY place t, and the first step not on the last M(F) = floor(alpha F)+k places of its side (F nodes).
Pure counting (parity ignored): does one cut into V (piece with v), A' and N (piece without v) give V again?  'top' = v on t, both ends free.
python3 inner_wish.py alpha k n words"""
import sys, random, collections
al, k, n, N = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); K = int(sys.argv[6]) if len(sys.argv) > 6 else 24   # least number of nodes of a piece
C = int(sys.argv[5]) if len(sys.argv) > 5 else 0   # C > 0: the wish is "within the first C places" instead
mu = lambda m: 8 * m // 25 - 3; M = lambda F: max(0, F - C) if C else int(al * F + 1e-9) + k
def rnd():
    a, b = random.random(), random.random()
    if random.random() < .5: b = a
    while True:
        w = ""; m = 0
        while m < n:
            bare = n - m == 1 or random.random() < (a if len(w) % 2 else b)
            if bare and w.endswith("00"):
                if n - m == 1: break
                bare = False
            w += "10"[bare]; m += 2 - bare
        if m == n: return w
def test(w, s, wish, show=False):
    L = len(w); pre = [[0, 0]]
    for i, a in enumerate(w): p = pre[-1][:]; p[i % 2] += 1; p[1 - i % 2] += a == "1"; pre.append(p)
    T = pre[-1]; r = s % 2; R = T[r]; F = T[0]; MF = M(F); ok = set(); bound = F - 1 - MF
    for c in range(1, L):
        X = pre[c]; Y = [T[0] - X[0], T[1] - X[1]]; nx, ny = sum(X), sum(Y)
        if min(nx, ny) < K: continue
        zs = (c - 1) % 2; P, Q = X[zs], Y[1 - zs]
        if s >= c:                                              # v right of the cut: V for y with the wish on u
            free = (not wish) or Y[0] >= M(F)                   # x outside by N
            if (free and Q - M(Q) <= P) or Q - M(Q) <= P - mu(nx): ok |= set(range(X[r], R))
            if not wish and Q - M(Q) <= P: ok |= set(range(Y[r]))
            if wish and Y[0] + 1 <= bound and M(Q) >= mu(nx) and Q <= P: ok |= set(range(Y[r]))
        else:                                                   # v left of the cut: x is the rest y (by N), V for the left piece
            if P - M(P) <= Q:                                   # wish on z, first step uncontrolled
                if not wish or X[0] - 1 <= bound: ok |= set(range(X[r]))
                if not wish: ok |= set(range(Y[r], R))
            if wish and P <= Q:                                 # wish on the first step, z uncontrolled
                if X[0] - 1 - M(X[0]) <= bound: ok |= set(range(X[r]))
                if X[0] - 1 - M(X[0]) + Y[0] <= bound: ok |= set(range(Y[r], R))
    if show and len(ok) < R: print(w, "step", s, "side sizes", T, "side of v", r, "missing places", sorted(set(range(R)) - ok))
    return R - len(ok), R
SHOW = len(sys.argv) > 7
random.seed(1); mis = collections.Counter(); tot = 0; where = collections.Counter()
for _ in range(N):
    w = rnd()
    for s in range(len(w)):
        for wish in ((0, 1) if s else (0,)): m, R = test(w, s, wish, SHOW and wish); mis[wish] += m; where[wish, 5 * s // len(w)] += m
        tot += R
print(f"alpha {al} k {k} n {n}: of {tot} pairs not given by one cut: top {100*mis[0]/tot:.1f}%, with wish {100*mis[1]/tot:.1f}%; wish, by fifth of the spine", [round(100 * where[1, i] / tot, 1) for i in range(5)], "top", [round(100 * where[0, i] / tot, 1) for i in range(5)])
