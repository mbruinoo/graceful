"""Outside-in zigzag of the path (A, w, p1..pL), then one two-leaf insert of B and a leaf (x on A or y on B? y needs B,
so: B with x), or singles; report two-port results.  Usage: python3 zscan2.py LMAX"""
import sys
from lines import tree_par, graceful, ports, compatible
from zscan import zig_out_in
def two_port(ln, par):
    pa, pb = ports(ln, par, 'A'), ports(ln, par, 'B')
    return [(ga, gb) for ga in pa for gb in pb if compatible(ln, par, ga, gb)]
if __name__ == "__main__":
    for L in range(4, int(sys.argv[1]) + 1, 3):
        par = tree_par(L); res = []
        for first in ('A', 'B'):
            other = 'B' if first == 'A' else 'A'; leaf = 'x1' if first == 'A' else 'y1'
            Z = zig_out_in([first, 'w'] + ['p%d' % i for i in range(1, L + 1)]); m = len(Z)
            for g1 in range(m + 2):
                for g2 in range(m + 2):
                    if g1 == g2: continue
                    ln = list(Z)
                    for v, g in sorted([(other, g1), (leaf, g2)], key=lambda t: t[1]): ln.insert(g, v)
                    if graceful(ln, par) and two_port(ln, par): res.append(' '.join(ln))
        print(L, L % 12, L % 15, len(res), res[0] if res and L < 45 else '')
