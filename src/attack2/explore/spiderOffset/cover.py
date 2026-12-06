"""Coverage of S(L,T), L >= some L0, by affine families of spiral deals.
Usage: python3 cover.py "2 2" LMIN LMAX PMAX NCHECK"""
import sys
from affine import find
T = list(map(int, sys.argv[1].split())); LMIN, LMAX, PMAX, N = map(int, sys.argv[2:6])
cache = {}; fams = []
for L in range(LMIN, LMAX + 1):
    for P in range(1, PMAX + 1):
        if any(L >= a and (L - a) % q == 0 for a, q, _ in fams if q == P): continue   # same class already
        r = find(T, L, P, N, cache)
        if r: fams.append((L, P, r[0]))
covered = lambda L: any(L >= a and (L - a) % q == 0 for a, q, _ in fams)
unc = [L for L in range(LMIN, LMAX + 1 + 60) if not covered(L)]
print("T=%s families (L0,P):" % T, [(a, q) for a, q, _ in fams])
print("uncovered L in [%d,%d]:" % (LMIN, LMAX + 60), unc)
for a, q, (D, S) in fams: print("  L=%d+%dn: T-labels %s + n*%s" % (a, q, D, S))
