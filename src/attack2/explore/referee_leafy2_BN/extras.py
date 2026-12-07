"""Referee BN: worked example, corollaries, extra arm, coverage table."""
from thmd import *

def edges_labels(lab2v, edges):
    pos = {v: i for i, v in enumerate(lab2v)}
    return sorted(tuple(sorted((pos[u], pos[v]))) for u, v in edges)

# Worked example: b=2, arms 2,1,1
ok, msg, lab2v, edges = run_conveyor(2, (2, 1, 1), Mof((2, 1, 1)) + 1)
print("example M =", Mof((2,1,1)), "ok", ok, msg)
mine = edges_labels(lab2v, edges)
theirs = sorted(tuple(sorted(map(int, e.split('-')))) for e in "0-1 0-2 5-8 2-6 4-9 3-9 0-7 0-8 0-9".split())
print("example edges", mine, "match report:", mine == theirs)

# Corollary 1: coronas K_{1,k} (b=1, k arms of 1)
bad = []
for k in range(0, 41):
    order = (1,) * k
    M = Mof(order)
    hyp = 1 + k >= 2 * M + 1
    if k > 0 and M != k // 2: bad.append(("M", k, M))
    if not hyp: bad.append(("hyp", k)); continue
    ok, msg, _, _ = run_conveyor(1, order, M + 1)
    if not ok: bad.append(("run", k, msg))
print("corona K_{1,k}, k=0..40: problems", bad)

# Corollary 2: spiders with k legs of length 2 (b=0, arms 1)
res = {}
for k in range(1, 41):
    order = (1,) * k
    M = Mof(order)
    hyp = k >= 2 * M + 1
    ok = run_conveyor(0, order, M + 1)[0] if hyp else None
    res[k] = (hyp, ok)
print("spider k legs of length 2: hypothesis holds exactly for odd k:",
      all(res[k][0] == (k % 2 == 1) for k in res), " construction ok for all odd k<=40:",
      all(res[k][1] for k in res if k % 2 == 1))

# Extra arm: after Theorem D, top insertion (w on c at 0) then s bottom insertions (on top = w)
def extra_arm(b, order, s):
    ok, msg, lab2v, edges = run_conveyor(b, order, Mof(order) + 1)
    if not ok: return False
    m = len(lab2v) - 1
    if usable(lab2v, edges, m + 1) is None: return False
    lab2v, edges = insert(lab2v, edges, m + 1, lab2v[0])
    for _ in range(s):
        m = len(lab2v) - 1
        if usable(lab2v, edges, 0) is None: return False
        lab2v, edges = insert(lab2v, edges, 0, lab2v[m])
        if not graceful(lab2v, edges): return False
    # find centre vertex id 0 and compare
    return rooted_canon(edges, 0, len(lab2v)) == target_canon(b, order + (s,))
cnt = 0; badx = []
for b in range(0, 6):
    for arms in arm_multisets(12):
        for order in multiset_perms(arms):
            if b + len(order) == 0: continue
            if b + len(order) >= 2 * Mof(order) + 1:
                for s in range(1, 6):
                    cnt += 1
                    if not extra_arm(b, order, s): badx.append((b, order, s))
print("extra arm checks", cnt, "failures", badx[:5])

# Coverage of leafy diameter-4 trees with >= 3 arms (b >= 1, k >= 3)
def Dcov(b, arms):
    return any(b + len(o) >= 2 * Mof(o) + 1 for o in multiset_perms(arms))
first = {}
for n in range(8, 19):
    tot = d = dx = 0
    for b in range(1, n):
        for arms in arm_multisets(n - 1 - b):
            if len(arms) < 3 or 1 + b + sum(s + 1 for s in arms) != n: continue
            tot += 1
            c1 = Dcov(b, arms)
            c2 = c1 or any(Dcov(b, arms[:i] + arms[i+1:]) for i in range(len(arms)))
            d += c1; dx += c2
            if not c1 and 'D' not in first: first['D'] = (n, b, arms)
            if not c2 and 'DX' not in first: first['DX'] = (n, b, arms)
    print(f"n={n}: Theorem D {d}, with appended arm {dx}, all {tot}")
print("first uncovered:", first)
