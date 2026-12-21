"""Wider scan of fold lines for T(i,j,L) with i+j small: outer zigzag of w,p1..pr (inside-out or outside-in),
fold block of p_{r+1}..p_L (inside-out or outside-in, both orientations), middle = any order of A, B, the fold and
i x's, j y's. Reports the two-port lines. Usage: python3 foldscan2.py LMIN LMAX IJMAX"""
import sys, itertools
from lines import tree_par, graceful, ports, compatible
def zig(names, inside_out, first_left):
    """zigzag block of a path: inside-out (names[0] in the centre) or outside-in (names[0] at an end)"""
    f = len(names)
    if f == 0: return []
    out = [None] * f
    if inside_out:
        c = f // 2 if first_left else (f - 1) // 2; out[c] = names[0]; l, r = c - 1, c + 1
        for i, v in enumerate(names[1:]):
            if (i % 2 == 0) == first_left: out[l] = v; l -= 1
            else: out[r] = v; r += 1
    else:
        l, r = 0, f - 1
        for i, v in enumerate(names):
            if (i % 2 == 0) == first_left: out[l] = v; l += 1
            else: out[r] = v; r -= 1
    return out
def halves(names, inside_out, w_left):
    Lh, Rh = [], []
    for i, v in enumerate(names):
        side_left = (i % 2 == 0) == w_left
        if inside_out:
            if side_left: Lh.insert(0, v)
            else: Rh.append(v)
        else:
            if side_left: Lh.append(v)
            else: Rh.insert(0, v)
    return Lh, Rh
def lines_for(L, i, j):
    items0 = ['A', 'B', 'F'] + ['x'] * i + ['y'] * j
    orders = set(itertools.permutations(items0))
    for r in range(0, L + 1):
        Z = ['w'] + ['p%d' % t for t in range(1, r + 1)]; F = ['p%d' % t for t in range(r + 1, L + 1)]
        for zio in (True, False):
            for wl in (True, False):
                Lh, Rh = halves(Z, zio, wl)
                for fio in (True, False):
                    for fl in (True, False):
                        fb = zig(F, fio, fl)
                        for order in orders:
                            mid = []
                            for o in order: mid += fb if o == 'F' else [o]
                            yield (r, zio, wl, fio, fl, ''.join(order)), Lh + mid + Rh
def two_port(line, par):
    pa, pb = ports(line, par, 'A'), ports(line, par, 'B')
    return [(ga, gb) for ga in pa for gb in pb if compatible(line, par, ga, gb)]
if __name__ == "__main__":
    L0, L1, IJ = map(int, sys.argv[1:4])
    for L in range(L0, L1 + 1, 3):
        par = tree_par(L); res = []
        for s in range(IJ + 1):
            for i in range(s + 1):
                j = s - i; hit = []
                for key, line in lines_for(L, i, j):
                    if graceful(line, par) and two_port(line, par): hit.append(key)
                if hit: res.append(((i, j), len(hit), hit[0]))
            if res: break
        print(L, "mod12", L % 12, res)
