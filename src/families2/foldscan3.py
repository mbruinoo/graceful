"""Fold lines with extras: [p_{r-1}..p2 w] X [fold of p_{r+1}..p_{L-e}] H [p1 p3 .. p_r] (and the mirror family with
w on the right; the zigzag may also start with A or B before w), where X and H are sequences drawn from A, B, the extra path dots p_{L-e+1}..p_L (in any order) and
up to LEAVES leaves x / y. Prints graceful two-port lines.  Usage: python3 foldscan3.py L EMAX LEAVES"""
import sys, itertools
from lines import tree_par, graceful, ports, compatible
from foldscan2 import zig, halves
L, EM, LV = map(int, sys.argv[1:4]); par = tree_par(L); seen = set()
for e in range(EM + 1):
    ext = ['p%d' % t for t in range(L - e + 1, L + 1)]
    for nl in range(LV + 1):
        for nx in range(nl + 1):
            items = ['A', 'B'] + ext + ['x%d' % (k + 1) for k in range(nx)] + ['y%d' % (k + 1) for k in range(nl - nx)]
            for r, zh in [(r, zh) for r in range(1, L - e) for zh in ('', 'A', 'B')]:
                Z = ([zh] if zh else []) + ['w'] + ['p%d' % t for t in range(1, r + 1)]; F = ['p%d' % t for t in range(r + 1, L - e + 1)]
                for wl in (True, False):
                    Lh, Rh = halves(Z, True, wl)
                    for fl in (True, False):
                        fb = zig(F, True, fl)
                        its = [t for t in items if t != zh]
                        for perm in itertools.permutations(its):
                            if any(perm[k][0] == perm[k + 1][0] in 'xy' and perm[k] > perm[k + 1] for k in range(len(perm) - 1)): continue
                            for cut in range(len(perm) + 1):
                                line = Lh + list(perm[:cut]) + fb + list(perm[cut:]) + Rh
                                if not graceful(line, par): continue
                                pa, pb = ports(line, par, 'A'), ports(line, par, 'B')
                                if any(compatible(line, par, ga, gb) for ga in pa for gb in pb):
                                    key = ' '.join(line)
                                    if key not in seen: seen.add(key); print(e, nx, nl - nx, key)
