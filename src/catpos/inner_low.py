"""Candidate V': first step within the first C places, spine node v (any step) on ANY place t >= tau(n) = floor(al n) - 3 of its side.
Counting only (parity ignored). Does one cut into V' (piece with v), A' and N (Statement N: an end takes every place) give V' again, and
does V' give every place of v when both ends are free ('top')?   python3 inner_low.py al C n words K [show]"""
import sys, random, collections
sys.argv, A = ["", "0", "0", sys.argv[3], "0"], sys.argv
al, C, n, N, K, show = float(A[1]), int(A[2]), int(A[3]), int(A[4]), int(A[5]), len(A) > 6
exec(open(__file__.replace("inner_low", "inner_wish")).read().split("def test")[0].split("K = ")[0].rsplit("al, k", 1)[0])
mu = lambda m: 8 * m // 25 - 3; tau = lambda m: max(0, int(al * m + 1e-9) - 3)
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
def pre(w):
    p = [[0, 0]]
    for i, a in enumerate(w): q = p[-1][:]; q[i % 2] += 1; q[1 - i % 2] += a == "1"; p.append(q)
    return p
def got(w, s, low):
    """places of v given by one cut; low: first step within the first C places; otherwise both ends free"""
    p = pre(w); T = p[-1]; L = len(w); r = s % 2; R = T[r]; ok = set()
    for c in range(1, L):
        X = p[c]; Y = [T[0] - X[0], T[1] - X[1]]; nx, ny = sum(X), sum(Y); zs = (c - 1) % 2; P, Q = X[zs], Y[1 - zs]
        if min(nx, ny) < K: continue
        if s >= c:                                                         # v in y; V' for y: u within the first C places
            if (P - C >= mu(nx)) if low else P >= C: ok |= set(range(X[r] + tau(ny), R))
            if s == c:                                                     # v = u on d: z on depth d, x by A' or N; rest free (N)
                ok |= {X[r] + d for d in range(Q) if (P - 1 - d >= mu(nx) if low else d < P)}
        else:
            if P <= Q: ok |= set(range(tau(nx), X[r]))                     # v in x with V', z anywhere, y by N inside
            if s == c - 1: ok |= {t for t in range(P) if P - 1 - t < Q and (t >= mu(nx) if low else True)}   # v = z
    if not low: ok |= {R - 1 - t for t in ok}
    return ok, R
random.seed(2); mis = [0, 0]; tot = [0, 0]; ex = []
for _ in range(N):
    w = rnd(); rw = w[::-1]
    for s in range(1, len(w)):
        ok, R = got(w, s, True); m = set(range(tau(n), R)) - ok; tot[0] += R - tau(n); mis[0] += len(m)
        if m: ex.append(f"  wish {w} step {s} of {len(w)} sides {pre(w)[-1]} side {s%2} tau {tau(n)} missing {min(m)}..{max(m)} ({len(m)})")
        ok, R = got(w, s, False); m = set(range(R)) - ok - got(rw, len(w) - 1 - s, False)[0]; tot[1] += R; mis[1] += len(m)
        if m: ex.append(f"  top {w} step {s} of {len(w)} sides {pre(w)[-1]} side {s%2} missing {min(m)}..{max(m)} ({len(m)})")
print(f"slope {al} C {C} n {n} least piece {K}: V' again: {100*mis[0]/tot[0]:.2f}% missing; every place of v: {100*mis[1]/tot[1]:.2f}% missing")
if show: random.shuffle(ex); print("\n".join(e[:230] for e in ex[:10]))
