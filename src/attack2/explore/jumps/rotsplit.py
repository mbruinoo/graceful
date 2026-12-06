# Test the decomposition grammar on interval-support (IS) multisets (zeros allowed):
#   (U) X = X1 u X2, both nonempty IS with sum 0;
#   (R) X = A u B, A and B "interval-valued" (all integers between min and max present),
#       |A| = a, |B| = b, sum A = a*b  (then A - b and B + a are IS with sum 0).
# Lemma R: if Y (size a) and Y' (size b) are jump multisets then (Y+b) u (Y'-a) is one.
# Reports IS multisets with no (U) and no (R) step.
import sys, itertools
from collections import Counter

def gen_IS(D):
    # all multisets of size D, sum 0, supp u {0} an interval
    res = []
    for M in range(0, D):
        for m in range(0, D):
            if (M == 0) != (m == 0): continue
            vals = list(range(-m, M + 1))
            # counts: c_v >= 1 for v != 0, c_0 >= 0
            base = [0 if v == 0 else 1 for v in vals]
            free = D - sum(base)
            if free < 0: continue
            k = len(vals)
            def rec(i, left, cur):
                if i == k:
                    if left == 0:
                        c = [base[j] + cur[j] for j in range(k)]
                        if sum(v * c[j] for j, v in enumerate(vals)) == 0:
                            res.append(tuple(sorted(Counter({v: c[j] for j, v in enumerate(vals) if c[j]}).elements())))
                    return
                for e in range(left + 1):
                    cur.append(e); rec(i + 1, left - e, cur); cur.pop()
            rec(0, free, [])
    return res

def interval_valued(c):
    ks = [v for v in c if c[v] > 0]
    if not ks: return False
    return all(c[v] > 0 for v in range(min(ks), max(ks) + 1))

def is_IS(c):
    ks = [v for v in c if c[v] > 0]
    if not ks: return False
    if sum(v * c[v] for v in ks) != 0: return False
    lo, hi = min(ks + [0]), max(ks + [0])
    return all(c[v] > 0 for v in range(lo, hi + 1) if v != 0)

def submultisets(c):
    ks = sorted(c)
    for counts in itertools.product(*[range(c[v] + 1) for v in ks]):
        yield Counter({v: n for v, n in zip(ks, counts) if n})

def step(X):
    c = Counter(X); D = len(X)
    for A in submultisets(c):
        a = sum(A.values())
        if a == 0 or a == D: continue
        B = c - A
        b = D - a
        sA = sum(v * n for v, n in A.items())
        if sA == 0 and is_IS(A) and is_IS(B):
            return ("U", A, B)
        if sA == a * b and interval_valued(A) and interval_valued(B):
            return ("R", A, B)
    return None

if __name__ == "__main__":
    Dmax = int(sys.argv[1])
    for D in range(2, Dmax + 1):
        L = gen_IS(D); bad = [X for X in L if step(X) is None]
        print(D, len(L), "IS multisets;", len(bad), "with no U/R step", bad[:6])
