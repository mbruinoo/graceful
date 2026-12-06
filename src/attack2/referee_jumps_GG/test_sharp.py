# Sharpness check: zero-sum multisets of size D <= N with every negative in {-1,-2}.
# Count non-jump ones (zero-free, and allowing zeros), majorisation, and whether
# P contains 1..M (Theorem A hypothesis) -- the latter would be a counterexample.
import sys
from common import *
N = int(sys.argv[1])
def parts(total, maxpart, k):
    if k == 0:
        if total == 0: yield []
        return
    for p in range(min(total, maxpart), 0, -1):
        if p * k < total: break
        for rest in parts(total - p, p, k - 1): yield [p] + rest
for zeros_allowed in (False, True):
    ncand = 0; nos = []; thmA = 0; thmA_fail = 0
    for D in range(1, N + 1):
        for z in (range(0, D + 1) if zeros_allowed else [0]):
            for n1 in range(0, D + 1):
                for n2 in range(0, D + 1 - n1):
                    k = D - z - n1 - n2
                    if k < 0: continue
                    if n1 + n2 == 0 and k > 0: continue
                    s = n1 + 2 * n2
                    for P in parts(s, D - 1, k):
                        X = P + [-1] * n1 + [-2] * n2 + [0] * z
                        ncand += 1
                        hyp = (not P) or set(range(1, max(P) + 1)) <= set(P)
                        j = is_jm(X)
                        if hyp:
                            thmA += 1
                            if not j: thmA_fail += 1
                        if not j: nos.append((X, hyp))
    print("zeros allowed" if zeros_allowed else "zero-free", ": D<=%d candidates %d, not jump %d, majorisation holds for %d, P contains 1..M among non-jump: %d; Theorem-A-hypothesis cases %d, of which non-jump %d"
          % (N, ncand, len(nos), sum(1 for X, h in nos if majorisation(X)), sum(1 for X, h in nos if h), thmA, thmA_fail))
    if not zeros_allowed:
        for X, h in nos[:5]: print("  e.g.", X)
