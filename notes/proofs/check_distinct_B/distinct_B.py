"""Reader B's checks for notes/proofs/distinct_B_31dec.md. Written from the text only; distinct.cpp was not read.
None of this is used in the proof. Needs numpy, scipy."""
import random, math
from fractions import Fraction as F
import numpy as np
random.seed(1); rng = np.random.default_rng(1)

# 1. pieces and hubs ------------------------------------------------------
def tree(n, kind):
    p = [-1]*n
    for v in range(1, n):
        if kind == 'rec': p[v] = random.randrange(v)
        elif kind == 'path': p[v] = v-1
        elif kind == 'deep': p[v] = max(0, v-1-int(random.expovariate(.4)))
        elif kind == 'hubby': p[v] = random.randrange(min(v, 6)) if random.random() < .5 else random.randrange(v)
    return p
def lca(a, b, p, dep):
    while a != b:
        if dep[a] < dep[b]: a, b = b, a
        a = p[a]
    return a
def close(S, p, dep, n):
    S = set(S); cnt = [0]*n            # v is an lca iff two child branches meet S
    up = [0]*n
    for v in range(n-1, -1, -1):
        if up[v] >= 2: S.add(v)
        if (v in S or up[v]) and v: up[p[v]] += 1
    return S
def structure(n, kind, h, kstar, closure=True):
    p = tree(n, kind); dep = [0]*n
    for v in range(1, n): dep[v] = dep[p[v]]+1
    un = [1]*n; S = {0}
    for v in range(n-1, 0, -1):
        if un[v] > h: S.add(v)
        else: un[p[v]] += un[v]
    S0 = len(S)
    if closure: S = close(S, p, dep, n)
    top = [v if v in S else None for v in range(n)]; size = {}; tails = {}; k = {s: 0 for s in S}
    for v in range(1, n):
        if v in S:
            if p[v] not in S: tails[top[p[v]]] = tails.get(top[p[v]], 0)+1
        else:
            top[v] = v if p[v] in S else top[p[v]]
            size[top[v]] = size.get(top[v], 0)+1
            if p[v] in S: k[p[v]] += 1
    H = {s for s in S if k[s] >= kstar}
    if H: H = close(H, p, dep, n)
    hc = {}
    for v in H:
        if v and p[v] in S and p[v] not in H: hc[p[v]] = hc.get(p[v], 0)+1
    return (S0 <= n/h+1, len(S) <= 2*n/h+1, max(size.values(), default=0) <= h, H <= S), max(tails.values(), default=0), max(hc.values(), default=0)
bad = 0; worst = [0, 0]; ctl = 0; N = 0
for kind in ('rec', 'path', 'deep', 'hubby'):
    for _ in range(300):
        n = random.randrange(5, 400); h = random.randrange(1, 25); ks = random.randrange(1, 8)
        c, t, hh = structure(n, kind, h, ks); N += 1
        bad += not all(c); worst = [max(worst[0], t), max(worst[1], hh)]
        ctl += structure(n, kind, h, ks, False)[1] > 1
print(f"1. {N} trees: size conditions broken {bad}; most hubs below a piece {worst[0]}, most high hubs right below a low one {worst[1]}"
      f"; control without the closure: {ctl} trees with two hubs below a piece")

# 2. pi one-to-one, and (star) --------------------------------------------
viol = mx = 0
for _ in range(200):
    m, sp, g, nh = random.randrange(3, 7), random.randrange(2, 5), random.randrange(6, 14), random.randrange(1, 4)
    ZH = nh; Z = ZH+random.randrange(0, 9); M = m*sp*g; owner = [random.randrange(nh) for _ in range(m*sp)]
    pi = {}
    for d in range(Z, Z+M):
        t = (d-Z)//g; x = d+owner[t]
        if (x-Z)//g == t: pi[d] = x
    viol += len(set(pi.values())) != len(pi)
    for y in range(ZH, Z+M):
        for e in (1, -1): mx = max(mx, sum(pi.get(d) == y+e*d for d in pi))
print(f"2. 200 strip patterns: pi not one-to-one {viol}; most linked pairs for one y >= Z_H: {mx}")

# 3. blocks a that can matter for a length d -------------------------------
cases = over = tight = 0
for m in range(5, 40):
    for K in range(1, 6):
        w = 2*K+1
        for eps in (1, -1):
            A = [a for a in range(m) if K <= a <= m-1-K and abs(m-1-2*a) > K and (a < (m-1)/2) == (eps == 1)]
            for delta in range(m+1):
                c = sum(any(abs(a+eps*(delta+s)-(m-1-a)) <= K for s in (0, 1)) for a in A)
                cases += 1; over += c > K+1; tight += c == K+1
print(f"3. {cases} cases: more than K+1 blocks {over}, exactly K+1 {tight}")

# 4. F3 and the squares in the round lemma, parents chosen AFTER the dealing
B, q = 6000, .12
X = (rng.random(B) < q).astype(float); D = (rng.random(4*B) < q)-q     # block = [2B,3B), parents in [0,B)
W = np.array([X*D[2*B+np.arange(B)-y] for y in range(0, B, 2)], dtype=np.float32)
G = W@W.T; dia = np.diag(G).copy(); np.fill_diagonal(G, 0)
V = math.sqrt(q**3*B*math.log(B))
print(f"4. F3 over {len(G)*(len(G)-1)//2} pairs y,y': largest |sum| = {np.abs(G).max()/V:.2f} * sqrt(q^3 B ln B); largest diagonal = {dia.max()/(q*q*B):.2f} q^2 B")
Np = int(q*B)
def excess(I):
    s = W[I].sum(0); return np.maximum(s, 0).sum()/(q*B*q*q*B)
rnd = excess(rng.choice(len(W), Np, replace=False))
best = 0
for _ in range(20):                       # adversary: pick x-set, then parents that see it most; iterate
    sgn = rng.random(B) < .5
    for _ in range(8):
        I = np.argsort(-(W@sgn.astype(np.float32)))[:Np]; sgn = W[I].sum(0) > 0
    best = max(best, excess(I))
bound = math.sqrt(1/(q*q*B)+np.abs(G).max()/(q**3*B))
print(f"   share of excess triples: random parents {rnd:.3f}, parents picked against the dealing {best:.3f}, bound of the lemma {bound:.3f}")

# 5. exponents, exactly ----------------------------------------------------
c = F(1, 130); h = F(7, 2)*c; m = F(19, 2)*c; w = m/2; ks = F(61, 100); th = 7*c; H = 1-ks; g = H+F(3, 2)*c
Bl = 1-m; DD = Bl-2*th
lam = {'fourth root': -(Bl-3*th)/4, 'j>=1 matching': (h-DD)/3, 'j=0 matching': (ks-m-DD)/3, 'uH main': m+H+g-1, 'uH root': (m+H-1)/2,
       'uH log': m+H-1, 'number root': -(Bl-th)/2, 'Z_H/B': H-Bl}
for k, v in lam.items(): assert h+th+v < -c, k; assert v < -3*c, k
for k, v in {'hw/m': h+w-m, 'third': F(3, 2)*h+(m+th-1)/2, 'fourth': 2*h+m+th-1, '1/w': -w, 'Z_H/g': H-g}.items(): assert v < -c, k
for k, v in {'thin': h-th, 'tails': -h, 'E': w-m}.items(): assert v < -3*c, k
assert m+g < 1-c and 1-h+2*c < 1-c and 1-3*c-m > F(4, 5)
print("5. Theorem 2: every strict inequality holds at c = 1/130;", {k: f"{float(v/c):.1f}c" for k, v in lam.items()})
h = F(1, 10); m = F(1, 5); w = m/2; ks = F(7, 10); H = 1-ks; g = F(2, 5); Bl = 1-m
t1 = [-h, m+g-1, h-Bl/2, w-m, -w, h-Bl/3, (ks-1)/3, F(3, 4)*h-Bl/4, H-Bl, H-g, m+H+g-1, (m+H-1)/2]
h = F(1, 9); m = F(2, 9); w = m/2; Bl = 1-m
t2 = [-h, h-Bl/2, w-m, -w, (h-Bl)/3+F(2, 3)*h, F(3, 4)*h-Bl/4]
assert max(t1) == F(-1, 10) and max(t2) == F(-1, 9)
print("   Theorem 1: largest exponent", max(t1), "; bounded degree", max(t2))

# 6. best c this method gives: a linear program ----------------------------
from scipy.optimize import linprog
v = dict(e=0, h=1, m=2, w=3, k=4, t=5, g=6); A = []; b = []      # g = exponent of g/|H|
def le(const, **co):                                          # const + sum co*var <= 0
    r = [0]*7
    for a, x in co.items(): r[v[a]] = x
    A.append(r); b.append(-const)
U = [dict(const=-1/4, m=1/4, t=3/4), dict(const=-1/3, m=1/3, t=2/3, h=1/3), dict(const=-1/3, k=1/3, t=2/3), dict(const=1, m=1, k=-2, g=1), dict(const=0, m=1/2, k=-1/2)]
for u in U:
    x = dict(u); x['h'] = x.get('h', 0)+1; x['t'] = x.get('t', 0)+1; x['e'] = 1; le(**x)
    x = dict(u); x['e'] = 3; le(**x)
le(0, h=1, w=1, m=-1, e=1); le(0, e=1, w=-1); le(0, e=1, g=-1); le(-.5, h=1.5, m=.5, t=.5, e=1); le(-1, h=2, m=1, t=1, e=1)
le(0, h=1, t=-1, e=3); le(0, h=-1, e=3); le(0, w=1, m=-1, e=3); le(0, m=1, k=-1, g=1, e=1)
r = linprog([-1]+[0]*6, A_ub=A, b_ub=b, bounds=[(0, 1)]*7)
print("6. supremum of c in the same scheme:", F(r.x[0]).limit_denominator(2000), {k: str(F(r.x[i]/r.x[0]).limit_denominator(200)) for k, i in v.items()})

# 7. explicit sizes for c = 1/101, all constraints re-checked with exact fractions and strictly
A2 = [row+[0] for row in A]
for i in range(len(A2)): A2[i][-1] = 101.
r = linprog([0]*7+[-1], A_ub=A2, b_ub=b, bounds=[(1/101, 1/101)]+[(0, 1)]*6+[(0, 1)])
z = [F(1, 101)]+[F(round(x*101*200), 101*200) for x in r.x[1:7]]
s = max(sum(F(co).limit_denominator(12)*x for co, x in zip(row, z))-F(bb).limit_denominator(12) for row, bb in zip(A, b))
assert s < 0
print("7. c = 1/101 works with exponents (in units of c, k* as a number):", {k: str(z[i]*101) if k != 'k' else str(z[i]) for k, i in v.items()}, "; least slack", f"{float(-s*101):.4f}c")
