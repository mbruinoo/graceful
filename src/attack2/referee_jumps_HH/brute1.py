import itertools, sys
from collections import Counter
from lemmaS import lemmaS, jumps

def zero_free_sumzero(D):
    # multisets size D of nonzero ints in [-(D-1),D-1] sum 0
    vals = [v for v in range(-(D-1), D) if v]
    for comb in itertools.combinations_with_replacement(vals, D):
        if sum(comb) == 0: yield comb

def crit(X, D):
    pos = sum(x for x in X if x > 0)
    return pos == D-1 and abs(sum(1 for x in X if x >= 2) - sum(1 for x in X if x <= -2)) <= 1

def unimodal_sets(D):
    S = set()
    for A in range(1 << (D-2)) if D >= 2 else []:
        asc = [1] + [j+2 for j in range(D-2) if A >> j & 1] + [D]
        desc = [D] + [j+2 for j in range(D-2) if not (A >> j & 1)][::-1] + [1]
        if D == 1: continue
        seq = asc + desc[1:-1]   # cycle visiting order starting at 1
        rho = [0]*(D+1)
        for i in range(D): rho[seq[i]] = seq[(i+1) % D]
        S.add(tuple(sorted(rho[i]-i for i in range(1, D+1))))
    return S

def ribbon_sets(D):
    S = set(); bad = 0
    for alpha in range(1, D):
        beta = D-alpha
        # b,c nondecreasing sequences in [0,beta], c_i>b_i, max c = beta... rows widths>=1
        seqs = list(itertools.combinations_with_replacement(range(beta+1), alpha))
        for b in seqs:
            for c in seqs:
                if any(b[i] >= c[i] for i in range(alpha)): continue
                if max(c) != beta: continue
                # rows all covered
                w = [sum(1 for i in range(alpha) if b[i] <= y < c[i]) for y in range(beta)]
                if min(w) < 1: continue
                # ribbon: consecutive overlap exactly 1, i,i+2 disjoint
                ok = all(c[i]-b[i+1] == 1 for i in range(alpha-1))
                if not ok: continue
                rho = lemmaS(list(b), list(c))
                # single cycle?
                seen = 1; x = rho[1]
                while x != 1: x = rho[x]; seen += 1
                if seen != D: bad += 1
                S.add(tuple(sorted(rho[i]-i for i in range(1, D+1))))
    return S, bad

for D in range(2, 9):
    U = unimodal_sets(D); R, bad = ribbon_sets(D)
    C = {tuple(sorted(X)) for X in zero_free_sumzero(D) if crit(X, D)}
    print(D, "unimodal", len(U), "ribbon", len(R), "crit", len(C), "U==C", U == C, "R==C", R == C, "ribbon non-single-cycle", bad)
    if U != C: print("  U-C", sorted(U-C)[:5], "C-U", sorted(C-U)[:5])
