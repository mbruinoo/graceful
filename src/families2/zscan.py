"""Outside-in zigzag of the path (A, w, p1..pL) (or (B, w, ...)), then single inserts of B, then of x / y leaves,
each graceful; report which L give a two-port line after 1 or 2 leaves.  Usage: python3 zscan.py LMAX"""
import sys
from lines import tree_par, graceful, ports, compatible
def zig_out_in(names):
    M = len(names); line = [None] * M; l, r = 0, M - 1
    for i, v in enumerate(names):
        if i % 2 == 0: line[r] = v; r -= 1
        else: line[l] = v; l += 1
    return line
def grow(line, par, items):
    """all lines reachable by single graceful inserts of the items, in the given order"""
    out = [line]
    for it in items:
        nxt = []
        for ln in out:
            for g in range(len(ln) + 1):
                nl = ln[:g] + [it] + ln[g:]
                if graceful(nl, par): nxt.append(nl)
        out = nxt
    return out
if __name__ == "__main__":
    for L in range(4, int(sys.argv[1]) + 1, 3):
        par = tree_par(L); res = []
        for first in ('A', 'B'):
            other = 'B' if first == 'A' else 'A'
            Z = zig_out_in([first, 'w'] + ['p%d' % i for i in range(1, L + 1)])
            for extra in (['x1'], ['y1'], ['x1', 'x2'], ['y1', 'y2'], ['x1', 'y1'], ['y1', 'x1']):
                for ln in grow(Z, par, [other] + extra):
                    pa, pb = ports(ln, par, 'A'), ports(ln, par, 'B')
                    if any(compatible(ln, par, ga, gb) for ga in pa for gb in pb):
                        res.append((first, ''.join(e[0] for e in extra), ' '.join(ln)))
        best = sorted(res, key=lambda t: len(t[1]))
        print(L, L % 12, L % 15, len(res), best[0][:2] if best else None, best[0][2] if best and L < 40 else '')
