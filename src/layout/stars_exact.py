"""stars_exact.py : for all multisets of k star sizes, least number of whole-star pieces rule: does ANY order, side, and choice of the two stars beside r work with exactly k - 2 cuts? Direct test on the line, no linear algebra."""
import itertools, sys
def works(S):
    n = sum(S) + 1; k = len(S)
    for a, b in itertools.permutations(range(k), 2):
        rest = [i for i in range(k) if i not in (a, b)]
        for o in set(itertools.permutations([S[i] for i in rest])):
            for pos in range(k - 1):
                for sd in itertools.product((0, 1), repeat=k - 2):
                    lo, hi = 0, n - 1; C = []; r = None; F = []; P = list(zip(o, sd)); P.insert(pos, None)
                    for q in P:
                        if lo or hi < n - 1: F.append(hi - lo + 1)
                        if q is None: lo += 1; hi -= S[a] - 1; r = hi; hi -= 1; lo += 1; hi -= S[b] - 1
                        elif q[1]: C.append(hi); hi -= 1; lo += q[0] - 1
                        else: C.append(lo); lo += 1; hi -= q[0] - 1
                    if sorted(abs(c - r) for c in C) == sorted(F): return True
    return False
for k, M in ((3, 9), (4, 8), (5, 6)):
    y = [S for S in itertools.combinations_with_replacement(range(2, M + 1), k) if works(S)]; t = len(list(itertools.combinations_with_replacement(range(2, M + 1), k)))
    d = [S for S in y if len(set(S)) == k]; print("k = %d, sizes 2..%d: %d of %d multisets work; all sizes different: %d, e.g. %s; not working e.g. %s" % (k, M, len(y), t, len(d), d[:3], [S for S in itertools.combinations_with_replacement(range(2, M + 1), k) if S not in y][:3]), flush=True)
