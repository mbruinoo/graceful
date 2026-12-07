"""Referee AQ: test the Tops Lemma in general.
1. Shadow formula: under the referee's range conditions, the lengths missing from the spiral
   are exactly the top labels plus 2c - M + r(c) for the holes c = 2q+g (random G, all q).
2. All core-puzzle solutions (G in a window, all bijections t) for k <= 4: is the deal valid
   whenever the conditions hold, and does 'q >= k' alone suffice?"""
import random, itertools
from ref import spiral_leg, valid, tops

def missing(m, used):
    s = [0] + spiral_leg(m, used)
    got = {abs(s[i+1]-s[i]) for i in range(len(s)-1)}
    return sorted(set(range(1, m+1)) - got), len(got) == len(s)-1

def cond(q, rho, k, G):
    return q >= max(G) - rho and q >= rho - k + 3 - 2*min(G)

random.seed(1)
bad = 0; tested = 0
for _ in range(20000):
    k = random.randint(1, 12)
    G = random.sample(range(-2*k-3, 2*k+4), k)
    q = random.randint(1, 6*k+10); rho = random.randint(0, 2)
    if not cond(q, rho, k, G): continue
    M = 3*q + rho; m = M + k; L = M - k
    if L < 1: continue
    holes = [2*q+g for g in G]
    used = {0} | set(range(m-k+1, m+1)) | set(holes)
    if len(used) != 2*k+1: bad += 1; continue
    pred = sorted(list(range(m-k+1, m+1)) +
                  [2*c - M + sum(1 for d in holes if d > c) for c in holes])
    miss, distinct = missing(m, used)
    tested += 1
    if miss != pred or not distinct: bad += 1
print(f"shadow formula: {tested} random instances under the conditions, {bad} mismatches")

# exact minimal-q test: for random G, find all q in 1..60 where formula holds vs conditions
viol = 0
for _ in range(3000):
    k = random.randint(1, 8); G = random.sample(range(-2*k-3, 2*k+4), k); rho = random.randint(0, 2)
    for q in range(1, 60):
        M = 3*q+rho; m = M+k; L = M-k
        if L < 1 or not cond(q, rho, k, G): continue
        holes = [2*q+g for g in G]
        used = {0} | set(range(m-k+1, m+1)) | set(holes)
        pred = sorted(list(range(m-k+1, m+1)) + [2*c-M+sum(1 for d in holes if d > c) for c in holes])
        if missing(m, used)[0] != pred: viol += 1
print("second pass mismatches:", viol)

for k in range(1, 5):
    W = range(-3*k-3, 3*k+4)
    sols = []
    for G in itertools.combinations(W, k):
        r = {g: sum(1 for h in G if h > g) for g in G}
        for rho in range(3):
            rhs = sorted(2*rho + k - 2*g - r[g] for g in G)
            for T in itertools.permutations(range(k)):
                if sorted(g+t for g, t in zip(G, T)) == rhs:
                    sols.append((G, T, rho))
    fails_cond = 0; fails_qk = []
    for G, T, rho in sols:
        for q in range(1, 40):
            L = 3*q + rho - k
            if L < 1: continue
            d = tops(L, k, list(G), list(T))
            ok = d is not None and valid(d, [L]+[2]*k) is None
            if cond(q, rho, k, G) and not ok: fails_cond += 1
            if q >= k and not ok: fails_qk.append((G, T, rho, q))
    spread = max(max(G)-min(G) for G, _, _ in sols) if sols else None
    print(f"k={k}: {len(sols)} core solutions with G in [{W.start},{W.stop-1}], max spread {spread}; "
          f"invalid under referee conditions: {fails_cond}; invalid with q>=k: {len(fails_qk)} e.g. {fails_qk[:2]}")
