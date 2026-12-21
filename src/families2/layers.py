"""Layered lines: the path (w, p1..pL) is cut into 3 pieces; each piece is a zigzag on one layer (layers nest from
the outside in; the innermost layer is a contiguous block, the others have a left part and a right part).  Each
zigzag is inside-out or outside-in and starts on the left or the right.  A, B and the leaves go into the gaps
between layers (left or right side), in any order.  Prints graceful two-port lines.
Usage: python3 layers.py L NX NY"""
import sys, itertools
from lines import tree_par, graceful, ports, compatible
def layer_parts(names, inside_out, first_left):
    """left part (outer to inner order as slots) and right part, for a non-innermost layer"""
    Lp, Rp = [], []
    for i, v in enumerate(names):
        left = (i % 2 == 0) == first_left
        if inside_out:   # first dot innermost
            (Lp.insert(0, v) if left else Rp.append(v))
        else:            # first dot outermost
            (Lp.append(v) if left else Rp.insert(0, v))
    return Lp, Rp
def block(names, inside_out, first_left):
    f = len(names); out = [None] * f
    if f == 0: return []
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
L, NX, NY = map(int, sys.argv[1:4]); par = tree_par(L)
P = ['w'] + ['p%d' % i for i in range(1, L + 1)]
items = ['A', 'B'] + ['x%d' % (i + 1) for i in range(NX)] + ['y%d' % (i + 1) for i in range(NY)]
seen = set()
for r in range(1, L):
    for s in range(r + 1, L + 1):
        pieces = [P[:r], P[r:s], P[s:]]
        if not pieces[2]: continue
        for order in itertools.permutations(range(3)):
            for o1, o2, o3, f1, f2, f3 in itertools.product((True, False), repeat=6):
                l1L, l1R = layer_parts(pieces[order[0]], o1, f1)
                l2L, l2R = layer_parts(pieces[order[1]], o2, f2)
                inner = block(pieces[order[2]], o3, f3)
                skel = [l1L, l2L, inner, l2R, l1R]     # gaps: after l1L (g0), after l2L (g1), after inner (g2), after l2R (g3)
                for assign in itertools.product(range(4), repeat=len(items)):
                    gaps = {g: [it for it, a in zip(items, assign) if a == g] for g in range(4)}
                    for perms in itertools.product(*[list(itertools.permutations(gaps[g])) for g in range(4)]):
                        line = l1L + list(perms[0]) + l2L + list(perms[1]) + inner + list(perms[2]) + l2R + list(perms[3]) + l1R
                        if not graceful(line, par): continue
                        pa, pb = ports(line, par, 'A'), ports(line, par, 'B')
                        if any(compatible(line, par, ga, gb) for ga in pa for gb in pb):
                            key = ' '.join(line)
                            if key not in seen: seen.add(key); print(key, flush=True)
