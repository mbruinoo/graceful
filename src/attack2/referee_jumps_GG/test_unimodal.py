# Unimodal-cycle criterion, brute force.
# Claim: zero-free X (size D) is the jump multiset of a unimodal cycle
#        iff sum X+ = D-1 and |#{x>=2} - #{x<=-2}| <= 1.
# We test both with and without the hypothesis sum X = 0.
import itertools, sys
from common import *
N = int(sys.argv[1]) if len(sys.argv) > 1 else 11
for D in range(2, N + 1):
    U = set()
    inner = list(range(2, D))
    for r in range(len(inner) + 1):
        for A in itertools.combinations(inner, r):
            up = [1] + list(A) + [D]
            dn = [D] + sorted(set(inner) - set(A), reverse=True) + [1]
            cyc = up[:-1] + dn[:-1]
            rho = [0] * D
            for i in range(D):
                rho[cyc[i] - 1] = cyc[(i + 1) % D]
            U.add(tuple(jumps(rho)))
    vals = [v for v in range(-(D - 1), D) if v != 0]
    agree0 = dis0 = 0; dis_nosum = []
    for X in itertools.combinations_with_replacement(vals, D):
        crit = sum(x for x in X if x > 0) == D - 1 and abs(sum(1 for x in X if x >= 2) - sum(1 for x in X if x <= -2)) <= 1
        inU = X in U
        if sum(X) == 0:
            if crit == inU: agree0 += 1
            else: dis0 += 1
        elif crit:
            dis_nosum.append(X)
    print("D", D, "unimodal-cycle multisets", len(U), "zero-sum zero-free agree", agree0, "disagree", dis0,
          "| criterion true but sum!=0:", len(dis_nosum), dis_nosum[:1])
