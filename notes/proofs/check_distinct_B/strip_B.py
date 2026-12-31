"""Reader B's checks of "one strip per hub" (distinct_B_31dec.md). Own code; not used in the proof. Needs scipy."""
import random
from fractions import Fraction as F
from scipy.optimize import linprog
exec(open('distinct_B.py').read().split("bad = 0; worst")[0])      # tree(), close()
random.seed(7)
# 1. hubs put into H only to close it can have fewer than k* pieces
def closed_high(n, kind, h, ks):
    p = tree(n, kind); dep = [0]*n; un = [1]*n; S = {0}
    for v in range(1, n): dep[v] = dep[p[v]]+1
    for v in range(n-1, 0, -1):
        if un[v] > h: S.add(v)
        else: un[p[v]] += un[v]
    S = close(S, p, dep, n); k = {s: 0 for s in S}
    for v in range(1, n):
        if v not in S and p[v] in S: k[p[v]] += 1
    big = {s for s in S if k[s] >= ks}
    return big, (close(big, p, dep, n) if big else set()), k
tot = added = 0; least = 99
for _ in range(1200):
    ks = random.randrange(3, 8)
    big, H, k = closed_high(random.randrange(50, 400), random.choice(['rec', 'deep', 'hubby']), random.randrange(1, 8), ks)
    if H-big: tot += 1; added += len(H-big); least = min(least, min(k[s] for s in H-big))
print(f"1. {tot} of 1200 trees: closing H adds {added} hubs with fewer than k* pieces; fewest pieces at one of them: {least}")
# 2. one strip per strong hub, the same place in each block
nonin = mx = ctl = fit = 0
for _ in range(400):
    m, B = random.randrange(3, 7), random.randrange(30, 90); nh = random.randrange(2, 7); ZH = 6*nh
    ell = random.sample(range(ZH), nh); strong = random.randrange(1, nh); ks = [random.randrange(1, 30) for _ in range(strong)]
    Z = ZH+random.randrange(9); size = [B*x//sum(ks) for x in ks]; own = sum(([s]*size[s] for s in range(strong)), []); fit += len(own) > B
    own += [None]*(B-len(own)); pi = {}
    for d in range(Z, Z+m*B):
        s = own[(d-Z) % B]
        if s is not None:
            x = d+ell[s]
            if x < Z+m*B and (x-Z)//B == (d-Z)//B and own[(x-Z) % B] == s: pi[d] = x
    nonin += len(set(pi.values())) != len(pi)
    link = lambda y, e: sum(pi[d] == y+e*d for d in pi)
    for y in list(range(ZH, Z+m*B))+ell[strong:]: mx = max(mx, link(y, 1), link(y, -1))
    ctl = max(ctl, max(link(y, 1) for y in ell[:strong]))
print(f"2. 400 dealings: strips too long {fit}, pi not one-to-one {nonin}; most linked pairs for y >= Z_H or y at a hub without a strip: {mx}; control, y at a hub with a strip: {ctl}")
# 3. exponents
h, m, w, k = F(1, 9), F(2, 9), F(1, 9), F(2, 3); H = 1-k; Bl = 1-m
T = [-h, m-1, h-Bl/2, w-m, -w, h-Bl/3, (k-1)/3, F(3, 4)*h-Bl/4, H-Bl, m+2*H-1, (m+H-1)/2, m+H-1]
assert max(T) == F(-1, 9); print("3. Theorem 1, largest exponent", max(T))
def cons(e, h, m, w, k, t, one=1):          # all must be < 0
    B = one-m; H = one-k; need = h+t+e
    lam = [-(B-3*t)/4, (h-B+2*t)/3, (k-m-B+2*t)/3, -(B-t)/2, H-B]
    return [x+need for x in lam]+[x+3*e for x in lam]+[h+w-m+e, F(3, 2)*h+(m+t-one)/2+e, 2*h+m+t-one+e, e-w, H+m-k+e, m-k+2*e,
            h-t+3*e, 3*e-h, w-m+3*e, m-one+e, 3*e+m-F(1, 5)*one, F(-1)*h+3*e]
c = F(1, 91); u = [c*F(x) for x in ('1', '3.02', '5.06', '1.02', '48.6', '6.04')]; v = cons(*u); assert max(v) < 0
print("   Theorem 2, c = 1/91: all strict, least slack", f"{float(-max(v)/c):.3f}c")
z = [F(0)]*6; b0 = cons(*z); A = []
for i in range(len(b0)):
    A.append([float(cons(*[F(int(j == l)) for l in range(6)])[i]-b0[i]) for j in range(6)])
r = linprog([-1]+[0]*5, A_ub=A, b_ub=[-float(x) for x in b0], bounds=[(0, 1)]*6)
print("   supremum of c:", F(r.x[0]).limit_denominator(1000), "at (h,m,w,k*,thin)/c =", [round(x/r.x[0], 3) for x in r.x[1:]])
