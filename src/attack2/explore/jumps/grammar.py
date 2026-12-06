# Coverage test for the inductive scheme on IS multisets (zeros allowed):
#  (Z)  X = {0} u X', X' IS or empty
#  (C)  X is a unimodal cycle multiset: zero-free, sum P = D-1, |#{P>=2} - #{N>=2}| <= 1
#  (CU) X = W u X', W a unimodal cycle multiset, X' IS
#  (U)  X = X1 u X2 with X1, X2 IS
#  (R)  X = A u B, A, B interval-valued, sum A = |A||B|   (Lemma R)
import sys
from collections import Counter
from rotsplit import gen_IS, is_IS, interval_valued, submultisets

def unimodal(c):
    if c[0] > 0: return False
    D = sum(c.values())
    sP = sum(k * n for k, n in c.items() if k > 0)
    if sP != D - 1: return False
    x = sum(n for k, n in c.items() if k <= -2)
    y = sum(n for k, n in c.items() if k >= 2)
    return abs(x - y) <= 1

def step(X, rules):
    c = Counter(X); D = len(X)
    if "Z" in rules and c[0] and (D == 1 or is_IS(+(c - Counter({0: 1})))): return "Z"
    if "C" in rules and unimodal(c): return "C"
    for A in submultisets(c):
        a = sum(A.values())
        if a == 0 or a == D: continue
        B = c - A; b = D - a
        sA = sum(k * n for k, n in A.items())
        if sA == 0:
            if "U" in rules and is_IS(A) and is_IS(B): return "U"
            if "CU" in rules and unimodal(A) and is_IS(B): return "CU"
        if "R" in rules and sA == a * b and interval_valued(A) and interval_valued(B): return "R"
    return None

if __name__ == "__main__":
    Dmax = int(sys.argv[1]); rules = sys.argv[2].split(",")
    for D in range(1, Dmax + 1):
        L = gen_IS(D); bad = [X for X in L if step(X, rules) is None]
        print(D, len(L), "IS;", len(bad), "uncovered", bad[:5], flush=True)
