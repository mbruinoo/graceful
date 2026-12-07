import sys
from fixp import match
for m in range(3, int(sys.argv[1])+1):
    X = [x for x in range(m+1, 3*m+3) if x != 3*m]
    S = list(range(7*m+6, 9*m+7))
    res = []
    for ds in range(5*m+3, 7*m+6):
        if ds == 6*m: continue
        D = list(range(3*m+3, 5*m+3)) + [ds]
        P = [p for p in range(5*m+3, 7*m+6) if p not in (6*m, ds)]
        if sum(D) != sum(P) - sum(X) or sum(S) != sum(P) + sum(X): continue
        a = match(P, X, S, +1, 20); b = match(P, X, D, -1, 20)
        res.append((ds - m, isinstance(a, dict), isinstance(b, dict)))
    print(m, 'candidates d*-m, alpha ok, beta ok:', res, flush=True)
