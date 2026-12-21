"""Scan 'fold' lines of T(0,0,L): outer zigzag of w,p1..pr (inside out), a middle made of A, B and a fold block
of p_{r+1}..p_L (centre p_{r+1}), in any order. Report which L have a two-port fold line.
Usage: python3 foldscan.py LMAX"""
import sys, itertools
from lines import tree_par, graceful, ports, compatible
def fold_block(names, first_left):
    """names[0] in the centre, then alternately one step left/right, growing outward"""
    f = len(names); out = [None] * f; c = f // 2 if first_left else (f - 1) // 2
    # place so that it is a zigzag: names[0] at c, names[1] at c-1 (or c+1), names[2] at c+1 ...
    left, right = c - 1, c + 1; out[c] = names[0]
    for i, v in enumerate(names[1:]):
        if (i % 2 == 0) == first_left: out[left] = v; left -= 1
        else: out[right] = v; right += 1
    if None in out: return None
    return out
def zig_inside_out(names, w_left):
    """names[0]=w at inner end of one half, names[1] at the inner end of the other, outward"""
    Lh, Rh = [], []
    for i, v in enumerate(names):
        if (i % 2 == 0) == w_left: Lh.insert(0, v)
        else: Rh.append(v)
    return Lh, Rh
def fold_lines(L):
    for r in range(0, L + 1):
        Z = ['w'] + ['p%d' % i for i in range(1, r + 1)]; F = ['p%d' % i for i in range(r + 1, L + 1)]
        for wl in (True, False):
            Lh, Rh = zig_inside_out(Z, wl)
            for fl in (True, False):
                fb = fold_block(F, fl) if F else []
                if fb is None: continue
                for order in itertools.permutations(['A', 'B', 'F']):
                    mid = []
                    for o in order: mid += fb if o == 'F' else [o]
                    yield (r, wl, fl, ''.join(order)), Lh + mid + Rh
if __name__ == "__main__":
    LM = int(sys.argv[1])
    for L in range(1, LM + 1, 3):
        par = tree_par(L); good = []
        for key, line in fold_lines(L):
            if not graceful(line, par): continue
            pa, pb = ports(line, par, 'A'), ports(line, par, 'B')
            if any(compatible(line, par, ga, gb) for ga in pa for gb in pb): good.append(key)
        print(L, L % 12, L % 15, len(good), good[:4])
