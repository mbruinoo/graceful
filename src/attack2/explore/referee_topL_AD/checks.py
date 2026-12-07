"""Independent referee checks for topL/REPORT.md (not reusing its code)."""
import itertools, math
from fractions import Fraction

# (i) per-leg prefix cap min(4j, 2l-1): coins depend only on relative order,
#     so all permutations of 1..l cover every leg (any labels, any lengths).
def coins(x):
    l = len(x); w = []
    for j in range(l):
        c = 0
        if j >= 1 and x[j] < x[j-1]: c += 2
        if j+1 < l and x[j] < x[j+1]: c += 2
        if j == l-1: c += 1
        w.append(c)
    return w
for l in range(1, 10):
    best = [0]*(l+1)
    for p in itertools.permutations(range(1, l+1)):
        w = coins(p)
        assert sum(w) == 2*l-1
        order = sorted(range(l), key=lambda i: p[i])
        s = 0
        for j in range(1, l+1):
            s += w[order[j-1]]; best[j] = max(best[j], s)
    cap = [min(4*j, 2*l-1) for j in range(l+1)]
    assert best == cap, (l, best, cap)   # cap is attained, so it is also tight
print("(i) per-leg cap min(4j,2l-1) holds and is attained for l<=9")

# (ii) algebra: F = N(N+1)/2 - sum ladder*rank, 2F == (k-1)(N-k)+EO
for H in range(0, 30):
    for E in range(0, 30):
        for O in range(0, 30):
            k = E+O
            if k == 0: continue
            N = 2*H+E+k
            g = [4]*H + [3]*E + [1]*O + [0]*(N-H-k)
            assert len(g) == N and N-H-k == H+E
            F2 = N*(N+1) - 2*sum(gi*(r+1) for r, gi in enumerate(g))
            assert F2 == (k-1)*(N-k)+E*O, (H, E, O)
print("(ii) 2F = (k-1)(N-k)+EO for H,E,O < 30")

# (ii') the 'sum of t largest increments' step: exhaustive over small leg sets,
#      max over allocations sum B_l(j_i) == greedy G_t
def B(l, j): return min(4*j, 2*l-1)
for legs in [(1,), (2,), (2,2), (3,1), (4,3,2), (5,2,1), (3,3,3), (6,1,1,2)]:
    N = sum(legs)
    incs = sorted([B(l, j)-B(l, j-1) for l in legs for j in range(1, l+1)], reverse=True)
    for t in range(N+1):
        mx = max(sum(B(l, j) for l, j in zip(legs, js))
                 for js in itertools.product(*[range(l+1) for l in legs]) if sum(js) == t)
        assert mx == sum(incs[:t])
print("(ii') concave-allocation step verified on sample leg sets")

# (iii) corollaries
a = 3 - 2*math.sqrt(2)
for E in range(0, 200):
    for O in range(0, 200):
        if E+O: assert E*O <= a*(E+O)*(E+2*O) + 1e-9
print("(iii) EO <= a(E+O)(E+2O) for E,O<200")

def W_ok(m, E, O, Nk):  # integer form, Nk = N-k
    k = E+O
    return 2*m*Nk <= (k-1)*Nk + E*O
def least_k_legs2(m):
    # legs >= 2: N-k >= E+2O, and every value N-k >= E+2O is realisable
    # (lengthen legs by 2 keeps parity); W gets harder as N-k grows when 2m>k-1.
    k = 1
    while True:
        for E in range(k+1):
            O = k-E
            if W_ok(m, E, O, E+2*O): return k
        k += 1
seq = [least_k_legs2(m) for m in range(0, 41)]
for m in range(0, 41):
    assert seq[m] == math.ceil((2+math.sqrt(2))*(2*m+1)/4 - 1e-12), (m, seq[m])
print("(iii) least k (legs>=2) == ceil((2+sqrt2)(2m+1)/4) for m<=40;", seq[:12])
print("     2m+1 for m<=2:", [seq[m] == 2*m+1 for m in range(6)])

# legs>=1, some leg >=2: least k allowed is m+1?
def least_k_any(m):
    for k in range(1, 3*m+5):
        for E in range(k+1):
            O = k-E
            # N-k ranges: >= E (+2 if some odd leg >=3 used). enumerate small partitions
            for Nk in range(1, 4*k+4):
                if (Nk - E) % 2: continue               # N-k = E mod 2
                if Nk < E: continue
                if E == 0 and Nk < 2: continue
                if W_ok(m, E, O, Nk): return k
for m in range(0, 30):
    assert least_k_any(m) == m+1, (m, least_k_any(m))
print("(iii) some leg >=2, length-1 legs allowed: integer form gives least k = m+1, m<30")

# sharpness block (2,1^m)
def check_block(m, legs, dec=True):
    labs, lens = [], []
    for L in legs:
        prev, pl = 0, None
        for x in L:
            d = abs(x-prev); labs.append(x); lens.append(d)
            if dec and pl is not None and not d < pl: return False
            prev, pl = x, d
    N = len(labs)
    return sorted(labs) == list(range(m+1, m+N+1)) == sorted(lens)
for m in range(0, 60):
    legs = [(2*m+2, m+1)] + [(v,) for v in range(m+2, 2*m+2)]
    assert check_block(m, legs)
print("(iii) (2,1^m) block with long leg (2m+2,m+1) valid for m<60")

# (iv) counterexample and the m=10 block
cx = [(16,5,10),(14,4,11),(17,8),(15,7),(13,9),(12,6)]
print("(iv) m=3 counterexample valid (decreasing):", check_block(3, cx))
b10 = [(52,16,37),(48,11,29),(47,12,36),(46,13,32),(45,14,34),(44,18,35),(43,15,31),(42,19,33),(39,17,30),
       (55,21),(54,22),(53,23),(51,24),(50,25),(49,20),(41,26),(40,28),(38,27)]
print("     m=10 (9,9) block valid (decreasing):", check_block(10, b10), "k =", len(b10))
# multisets with legs>=2, k<=6 that W allows at m=3
allowed = []
for k in range(1, 7):
    for legs in itertools.combinations_with_replacement(range(2, 12), k):
        E = sum(1 for l in legs if l % 2 == 0); O = k-E; N = sum(legs)
        if W_ok(3, E, O, N-k): allowed.append(legs)
print("     m=3, k<=6, legs in 2..11 allowed by W:", allowed)
for m in range(0, 3):
    for k in range(1, 2*m+1):
        for legs in itertools.combinations_with_replacement(range(2, 14), k):
            E = sum(1 for l in legs if l % 2 == 0); O = k-E
            assert not W_ok(m, E, O, sum(legs)-k)
print("     m<=2: W excludes every k<=2m with legs>=2 (legs<=13)")

# (v) CP(m,0) counts and band-step count
for mm in range(1, 5):
    n = 2*mm+1; c = n+1
    cp = sum(1 for s in itertools.permutations(range(1, n+1))
             if sorted(i+s[i-1] for i in range(1, n+1)) == list(range(c-mm, c+mm+1)))
    U = list(range(-mm, mm+1))
    st = sum(1 for s in itertools.permutations(U)
             if sorted(y-sy for y, sy in zip(U, s)) == U)
    print(f"(v) m={mm}: #CP(m,0)={cp}, #sigma on [-m,m] with y-sigma(y) bijective={st}")

# graceful path 0,a1..aL (perm of 1..L) with |diffs| a perm of 1..L: unique zigzag?
for L in range(1, 10):
    sols = [p for p in itertools.permutations(range(1, L+1))
            if sorted(abs(x-y) for x, y in zip((0,)+p, p)) == list(range(1, L+1))]
    print(f"    L={L}: band orders with distinct band gaps: {sols if len(sols)<3 else len(sols)}")
