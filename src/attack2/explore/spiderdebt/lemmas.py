# Check every step of the lower-bound argument on ALL growth placements of S(2^k), small k.
# For each build, D = its max birth debt; the lemmas must hold with that D.
import sys
k = int(sys.argv[1]); m = 2 * k
# vertices: 0 centre, 1..k mids, k+1..2k tips (tip of mid i is k+i)
adj = {0: list(range(1, k + 1))}
for i in range(1, k + 1): adj[i] = [0, k + i]; adj[k + i] = [i]
stats = {"builds": 0, "fail": 0}
def analyse(steps, lab):
    # steps: list of (L, parentVertex, childVertex) for L = m-1..1 ; first bracket separately
    used = set([lab[v] for v in first])
    D = 0; info = []
    for L, p, c in steps:
        a, b = sorted((lab[p], lab[c]))
        d = sum(1 for z in used if a < z < b)
        D = max(D, d); used.add(lab[c]); info.append((L, p, c))
    cl = lab[0]
    cs = [(L, lab[c] - cl) for L, p, c in steps if p == 0 and L >= 2 * D + 2]
    dirs = set(1 if s > 0 else -1 for L, s in cs)
    ok = len(dirs) <= 1
    if not ok: return False, D
    sgn = dirs.pop() if dirs else 1
    rl = lambda x: sgn * (x - cl)        # reflected coordinate: centre at 0, A-steps go right
    A = {L: c for L, p, c in steps if p == 0 and L >= 2 * D + 2}
    tipstep = {p: (L, c) for L, p, c in steps if p != 0 and p <= k}
    Ap = []
    for L, x in A.items():
        ell, t = tipstep[x]
        if rl(lab[t]) > rl(lab[x]):        # tip to the right
            if ell > 2 * D + 1: return False, D
        else:
            if ell >= 2 * D + 2: Ap.append((L, ell, rl(lab[t])))
    Aset = set(A)
    S = []
    for L, ell, r in Ap:
        assert r == L - ell
        s = min(r, ell)
        if sum(1 for z in Aset if L - s < z < L) > D: return False, D       # (P)
        S.append((L, s))
    for tau in range(0, m + 1):                                             # covering
        if sum(1 for L, s in S if L - s < tau < L) > D + 1: return False, D
    if sum(s - 1 for L, s in S) > (D + 1) * (2 * k - 1): return False, D
    n = len(Ap)
    if n < k - 4 * D - 3: return False, D
    return True, D
def rec(L, lab, used, steps):
    if L == 0:
        stats["builds"] += 1
        ok, D = analyse(steps, lab)
        if not ok: stats["fail"] += 1
        return
    for v in list(lab):
        for w in adj[v]:
            if w in lab: continue
            for y in (lab[v] - L, lab[v] + L):
                if 0 <= y <= m and y not in used:
                    lab[w] = y; used.add(y); steps.append((L, v, w))
                    rec(L - 1, lab, used, steps)
                    steps.pop(); used.discard(y); del lab[w]
for v in adj:
    for w in adj[v]:
        for (a, b) in ((0, m), (m, 0)):
            first = (v, w)
            rec(m - 1, {v: a, w: b}, {a, b}, [])
print(k, stats)
