"""Affine families of spiral deals.
A family: T-labels x_v + s_v*n, m + P*n, long leg = spiral of the complement.  Found by matching spiral deals
at L and L+P, then checked for n = 0..NCHECK by the definition.
Usage: python3 affine.py "2 2" LMIN LMAX PMAX [NCHECK]
Prints, for each L, the families found (base deal, slopes, period) -- first one per (L, P)."""
import sys, subprocess, itertools
from pump import spiral, is_valid_deal, deal_from_T

def deals(T, L, cap=200000):
    out = subprocess.run(['/tmp/claude-0/spiraldeals'] + T.split() + ['--', str(L), str(cap)], capture_output=True, text=True).stdout
    return [[list(map(int, leg.split(','))) for leg in line.split('|')] for line in out.split()]

def valid_spiral(Tl, m):
    sp, X = deal_from_T(Tl, m)
    if not is_valid_deal([sp] + Tl, m): return False
    return abs(sp[-1] - sp[-2]) == 1 if len(sp) >= 2 else True

def family_ok(D1, S, m, P, N):
    for n in range(N + 1):
        Tl = [[x + s * n for x, s in zip(leg, sl)] for leg, sl in zip(D1, S)]
        if not valid_spiral(Tl, m + P * n): return False
    return True

def leg_perms(T):
    # equal legs may be matched in any order
    idx = list(range(len(T)))
    for p in itertools.permutations(idx):
        if all(T[i] == T[p[i]] for i in idx): yield p

def find(T, L, P, N, cache):
    t = sum(T); m = L + t
    if L not in cache: cache[L] = deals(' '.join(map(str, T)), L)
    if L + P not in cache: cache[L + P] = deals(' '.join(map(str, T)), L + P)
    res = []
    for D1 in cache[L]:
        for D2 in cache[L + P]:
            for p in leg_perms(T):
                D2p = [D2[p[i]] for i in range(len(T))]
                S = [[b - a for a, b in zip(l1, l2)] for l1, l2 in zip(D1, D2p)]
                if family_ok(D1, S, m, P, N): res.append((D1, S))
    return res

if __name__ == "__main__":
    T = list(map(int, sys.argv[1].split())); LMIN, LMAX, PMAX = map(int, sys.argv[2:5]); N = int(sys.argv[5]) if len(sys.argv) > 5 else 8
    cache = {}
    for L in range(LMIN, LMAX + 1):
        line = []
        for P in range(1, PMAX + 1):
            r = find(T, L, P, N, cache)
            if r: line.append("P=%d: %s slopes %s" % (P, r[0][0], r[0][1]))
        print("L=%d m=%d  %s" % (L, L + sum(T), " ; ".join(line) if line else "none")); sys.stdout.flush()
