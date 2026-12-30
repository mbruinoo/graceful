"""1. Lattice (section 3) and 2. congruence (section 4)."""
from common import *
import sys
rng = random.Random(1); ok = True
def say(name, good):
    global ok; ok &= good; print(("pass  " if good else "FAIL  ")+name)
# the quotient (sum-zero integer vectors)/Lambda should have order exactly k.
def index(k, d, zs=None):
    H = hermite(gens(k, d, zs))
    # W cap Z^2k has basis e_i-e_{i+1} in each block: drop the last coordinate of each block, determinant = index
    R = hermite([[r[i] for i in range(2*k) if i not in (k-1, 2*k-1)] for r in gens(k, d, zs)])
    if len(R) < 2*k-2: return None
    p = 1
    for c, r in R: p *= abs(r[c])
    return p
res = {(k, d): index(k, d) for d in (1, 2) for k in range(2, 11 if d == 2 else 15)}
say("index of Lambda in the sum-zero vectors is k (d=1: k<=14, d=2: k<=10)", all(v == k for (k, d), v in res.items()))
def killed(k, d, slope):  # does alpha = -slope*y/k, beta = e/k kill every generator?
    return all(sum(-slope*y*g[y] + y*g[k+y] for y in range(k)) % k == 0 for g in gens(k, d))
say("H kills Lambda with slope d", all(killed(k, d, d) for k, d in res))
say("control: slope 1 for d=2 must NOT kill it", not any(killed(k, 2, 1) for k in range(2, 11)))
c = [index(k, 2, [(z, z) for z in range(k)]) for k in (2, 4, 6)]
say(f"control: patterns z1=z2 only must give another lattice (index {c} for k=2,4,6)", c != [2, 4, 6])

# congruence against real membership, I = a set of leaves, or of degree-2 nodes
def setup(par):
    n = len(par); nb = [[] for _ in par]
    for v in range(1, n): nb[v].append(par[v]); nb[par[v]].append(v)
    s = [0]*n; s[0] = 1
    for v in range(1, n): s[v] = -s[par[v]]
    return nb, s
def counts(par, s, x, k):
    V = [0]*(2*k)
    for v in range(len(par)):
        V[x[v]] += 1
        if v:
            p = par[v]; V[k+(s[v]*x[v]+s[p]*x[p]) % k] += 1
    return V
def tau(m, k):
    T = [0]*(2*k)
    for i in range(m+1): T[i % k] += 1
    for i in range(1, m+1): T[k+i % k] += 1
    return T
agree = wrong = inside = tot = divfail = d3 = 0
lat = {(k, d): hermite(gens(k, d)) for d in (1, 2) for k in range(2, 10)}
for it in range(6000):
    n = rng.randrange(6, 60); par = random_tree(n, rng, it % 3); nb, s = setup(par); m = n-1
    k = rng.randrange(2, 10); S = m*(m+1)//2
    for d in (1, 2):
        I = []
        used = set()
        for u in range(n):
            if len(nb[u]) == d and not (used & set(nb[u]+[u])) or (d == 1 and len(nb[u]) == 1):
                if I and s[u] != s[I[0]]: continue
                I.append(u); used |= set(nb[u]+[u])
        if not I: continue
        ss = [a*s[I[0]] for a in s]       # rename colours so that I is top
        x = [rng.randrange(k) for _ in par]
        for u in I: x[u] = 0
        T = [a-b for a, b in zip(tau(m, k), counts(par, ss, x, k))]
        Iset = set(I)
        lhs = sum((ss[u]*len(nb[u])-d)*x[u] for u in range(n) if u not in Iset)
        mem = member(lat[k, d], T); con = (lhs-(1-d)*S) % k == 0
        tot += 1; agree += mem == con; inside += mem; wrong += mem != ((lhs-S) % k == 0)
        g = k
        for u in range(n):
            if u not in Iset: g = math.gcd(g, ss[u]*len(nb[u])-d)
        if ((1-d)*S) % g: divfail += 1
        if d == 2 and g not in (1, 3): divfail += 1
        d3 += d == 2 and g == 3
say(f"congruence = membership, {agree} of {tot} ({inside} inside)", agree == tot and inside > 100)
say(f"gcd divides the right side, and is 1 or 3 for d=2", divfail == 0)
say(f"control: right side S instead of (1-d)S must disagree sometimes ({wrong} times)", wrong > 0)
# trees with every weight = 2 mod 3 and a leaf: gcd 3 really occurs. Leaves are bottom (weight -1); top degree 2 mod 3, bottom degree 1 mod 3
hits = bad = 0
for it in range(400):
    par = [-1]; col = [1]; stack = [(0, 0)]
    while stack:
        v, up = stack.pop()
        if col[v] == 1: want = 2 if len(par) > 60 else rng.choice([2, 2, 5])
        else: want = 1 if len(par) > 60 else rng.choice([1, 4])
        for _ in range(want-up):
            par.append(v); col.append(-col[v]); stack.append((len(par)-1, 1))
    n = len(par); m = n-1; hits += 1; bad += (n % 3 != 0) or (m*n//2) % 3 != 0
say(f"trees built with all weights 2 mod 3: 3 | n and 3 | S in {hits-bad} of {hits}", bad == 0)
sys.exit(not ok)
