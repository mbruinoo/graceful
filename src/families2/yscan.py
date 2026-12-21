"""Family Y search: outside-in zigzag of (B, w, p1..pL) (B on the last slot, w on slot 0), A put in by one graceful
single insert, then c y's at the left end (end inserts on B), then one two-leaf step of x and y anywhere.
B stays on the right end, so every further y is an end insert.  Reports, per L, the (c, gap of A, x slot, y slot)
that work.  Usage: python3 yscan.py LMIN LMAX"""
import sys
from lines import tree_par, graceful
def zig_B(L):
    names = ['B', 'w'] + ['p%d' % i for i in range(1, L + 1)]
    M = len(names); line = [None] * M; l, r = 0, M - 1
    for i, v in enumerate(names):
        if i % 2 == 0: line[r] = v; r -= 1
        else: line[l] = v; l += 1
    return line
def scan(L, cmax=1):
    par = tree_par(L); Z = zig_B(L); out = []
    for g in range(len(Z) + 1):
        l1 = Z[:g] + ['A'] + Z[g:]
        if not graceful(l1, par): continue
        for c in range(cmax + 1):
            l2 = ['y%d' % (i + 1) for i in range(c)] + l1
            if not graceful(l2, par): continue
            m = len(l2)
            for gx in range(m + 2):
                for gy in range(m + 2):
                    if gx == gy: continue
                    nl = list(l2)
                    for v, s in sorted([('x1', gx), ('y%d' % (c + 1), gy)], key=lambda t: t[1]): nl.insert(s, v)
                    if graceful(nl, par) and nl[-1] == 'B': out.append((c, g, gx, gy))
    return out
if __name__ == "__main__":
    for L in range(int(sys.argv[1]), int(sys.argv[2]) + 1, 3):
        r = scan(L); print(L, L % 60, len(r), r[:4], flush=True)
