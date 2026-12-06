# Exhaustive small ranges and random large J for Theorems F, G, M; every placement checked.
import random, itertools
from rules import theorem_F, theorem_G, theorem_M, layers
from lib23 import check, base
from reach import multisets
tot = bad = 0
def run(P, sz, name):
    global tot, bad
    tot += 1; r = check(P, sz)
    if r: bad += 1; print("FAIL", name, sz, r)
cnt = {"F": 0, "G": 0, "M": 0}
for J, H in [(10, 7), (14, 5), (18, 4), (22, 3), (26, 3)]:
    for sz in multisets(J, 2, H):
        P = theorem_F(list(sz))
        if P: run(P, sz, "F"); cnt["F"] += 1
for J, H in [(7, 7), (11, 5), (15, 4), (19, 3), (23, 3)]:
    for sz in multisets(J, 1, H):
        P = theorem_G(list(sz))
        if P: run(P, sz, "G"); cnt["G"] += 1
print("exhaustive: F", cnt["F"], "G", cnt["G"], "checked", tot, "failures", bad)
rnd = random.Random(1)
nF = nG = nM = 0
for J in range(10, 203, 4):                       # Theorem F, random eligible vectors
    k = J // 2
    for _ in range(4):
        fam = rnd.choice([1, 2])
        C = sorted(set(range(1, k + 1, 2)) if fam == 1 else {1} | set(range(4, k, 2)))
        inner = sorted(rnd.sample(C, rnd.randint(1, min(4, len(C)))))
        Ns = inner + [J]; vs = sorted(rnd.sample(range(2, 60), len(Ns)), reverse=True)
        sz = []; prev = 0
        for n, v in zip(Ns, vs): sz += [v] * (n - prev); prev = n
        P = theorem_F(sz); assert P, (J, inner)
        run(P, sz, "F"); nF += 1
for J in range(7, 204, 4):                        # Theorem G
    for _ in range(4):
        k = (J - 1) // 2; n_r = rnd.randint(4, J - 1)
        inner = sorted(rnd.sample(range(1, J - n_r + 1), rnd.randint(0, min(3, J - n_r))))
        if inner: inner[-1] = J - n_r
        # enforce: evens first then odds
        ev = sorted(x for x in inner if x % 2 == 0); od = sorted(x for x in inner if x % 2)
        inner = [x for x in ev if not od or x < od[0]] + od
        Ns = inner + [J]; vs = sorted(rnd.sample(range(2, 60), len(Ns) - 1), reverse=True) + [1]
        sz = []; prev = 0
        for n, v in zip(Ns, vs): sz += [v] * (n - prev); prev = n
        P = theorem_G(sz)
        if P: run(P, sz, "G"); nG += 1
for J in list(range(5, 42, 4)) + list(range(7, 44, 4)) + [101, 151]:   # Theorem M
    st, M0, p, tau = base(J); k = J // 2
    for _ in range(4):
        sh = [t for t in range(-k, k + 1) if t]
        # random sum-zero increments: random positive part, balanced by a negative part
        inc = {t: 0 for t in sh}
        for _ in range(rnd.randint(1, 6)):
            a, b = rnd.randint(1, k), rnd.randint(1, k)
            inc[a] += b; inc[-b] += a            # rotation-shaped, keeps the sum zero
        u = rnd.randint(1, k); v = rnd.randint(1, k); w = u + v
        if w <= k: inc[u] += 1; inc[v] += 1; inc[-w] += 1
        assign = {t: M0 + inc[t] for t in sh}
        assign[0] = M0 + 10**6 // 10**6 * 0
        E = sum(inc.values()); assign[0] = M0 + 2 * k * E
        P = theorem_M(J, assign)
        if P: run(P, sorted(assign.values()), "M"); nM += 1
print("random: F", nF, "G", nG, "M", nM, "; total checked", tot, "failures", bad)
