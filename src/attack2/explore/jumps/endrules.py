# Coverage experiment: which statements H(X, v) -- "X has a realization with rho(D) = D + v"
# (v <= 0 a value of X) -- follow from smaller ones by a small set of rules?
# X ranges over IS multisets (zeros allowed). Uses gen_IS from rotsplit.py.
import sys
from collections import Counter
from rotsplit import gen_IS, is_IS, interval_valued, submultisets

def key(c): return tuple(sorted(Counter(c).elements()))

Dmax = int(sys.argv[1])
H = {}   # key -> set of v (<=0) proven
def has(X, v):  # H(X, v)
    return v in H.get(key(X), set())
def hasin(X, t):  # in-arc of D has jump t>=0 : H(-X, -t)
    return has(Counter({-k: n for k, n in Counter(X).items()}), -t)

for D in range(1, Dmax + 1):
    L = gen_IS(D)
    for X in L:
        c = Counter(X); got = set(); why = {}
        negs = sorted(set(v for v in c if v <= 0))
        for v in negs:
            s = -v
            # E0: v = 0: fixed point at D, rest IS (or empty)
            if v == 0:
                r = c.copy(); r[0] -= 1; r = +r
                if not r or is_IS(r): got.add(v); why[v] = "fix"; continue
            # E1: X' = X - {1, -s} + {-(s-1)}, H(X', -(s-1))   (s >= 1; s=1 gives 0)
            if s >= 1 and c[1] >= 1:
                r = c.copy(); r[1] -= 1; r[-s] -= 1; r[-(s - 1)] += 1; r = +r
                if is_IS(r) and has(r, -(s - 1)): got.add(v); why[v] = "E1"; continue
            # E2 (s = 1): X' = X - {t+1, -1} + {t}, in-arc of D-1 has jump t
            if s == 1:
                ok = False
                for t in [k for k in c if k >= 1]:
                    r = c.copy(); r[t] -= 1; r[-1] -= 1; r[t - 1] += 1; r = +r
                    if is_IS(r) and hasin(r, t - 1): ok = True; break
                if ok: got.add(v); why[v] = "E2"; continue
            # E4: union X1 (front) u X2 (back), H(X2, v)
            ok = False
            for A in submultisets(c):
                a = sum(A.values())
                if a == 0 or a == D: continue
                B = c - A
                sA = sum(k * n for k, n in A.items())
                if sA == 0 and is_IS(A) and is_IS(B) and has(B, v): ok = "U"; break
                # E5: Lemma R, front block A (size a) -> shifts +b, back block B (size b) -> shifts -a
                b = D - a
                if sA == a * b and interval_valued(A) and interval_valued(B):
                    Yp = Counter({k + a: n for k, n in B.items()})   # B + a
                    if v + a <= 0 and has(Yp, v + a): ok = "R"; break
            if ok: got.add(v); why[v] = ok
        H[key(X)] = got
        miss = [v for v in negs if v not in got]
        if miss and D <= Dmax: print("D=%d" % D, X, "unproved v:", miss)
    print("D", D, "done", len(L))
