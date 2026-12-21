"""Family G, L = 0 (mod 4), L >= 16: a buildable two-port line of T(1,0,L).
r = (L-6)/2 (odd).  Final line (w = p0):
  [p_{r-1} ... p2 w] p_L x [fold of p_{r+1}..p_{L-1}: even p's of r+3..L-2 descending, p_{r+1}, odd p's ascending] B A [p1 p3 ... p_r]
Chain: start p_{r+1} p_r; zig dots inward as in family F, but an odd zig dot is paired with the next EVEN fold dot
(the dots left of the fold centre), odd fold dots go in alone; then w; D(B, even fold dot); D(A, even fold dot);
the last odd fold dot p_{L-1}; finally D(p_L, x)."""
from famF import lines_from_order
def G_final(L):
    r = (L - 6) // 2; assert r % 2 == 1 and r >= 1
    P = lambda t: 'w' if t == 0 else 'p%d' % t
    left = [P(t) for t in range(r - 1, -1, -2)]
    fold = [P(t) for t in range(L - 1, r + 1, -1) if t % 2 == 0] + [P(r + 1)] + \
           [P(t) for t in range(r + 2, L) if t % 2 == 1]
    right = [P(t) for t in range(1, r + 1, 2)]
    return r, left + [P(L), 'x1'] + fold + ['B', 'A'] + right
def G_order(L):
    r, final = G_final(L)
    P = lambda t: 'w' if t == 0 else 'p%d' % t
    steps = [[P(r + 1), P(r)]]; i = r; j = r + 1
    while i > 0:
        z = i - 1
        if z % 2 == 0: steps.append([P(z)]); i = z; continue
        if (j + 1) % 2 == 1: steps.append([P(j + 1)]); j += 1
        steps.append([P(z), P(j + 1)]); i = z; j += 1
    for hub in ('B', 'A'):
        if (j + 1) % 2 == 1: steps.append([P(j + 1)]); j += 1
        steps.append([hub, P(j + 1)]); j += 1
    while j < L - 1: steps.append([P(j + 1)]); j += 1
    steps.append([P(L), 'x1'])
    return final, steps
if __name__ == "__main__":
    import sys
    from lines import tree_par, graceful, ports, compatible
    for L in range(8, int(sys.argv[1]) + 1, 4):
        final, steps = G_order(L); par = tree_par(L)
        ls = lines_from_order(final, steps)
        bad = [k for k, l in enumerate(ls) if not graceful(l, par)]
        pa, pb = ports(final, par, 'A'), ports(final, par, 'B')
        tp = [(ga, gb) for ga in pa for gb in pb if compatible(final, par, ga, gb)]
        print(L, L % 12, "chain ok" if not bad and len(ls[-1]) == L + 4 else "FAILS at %s" % bad[:3], "A", pa, "B", pb, "two-port", tp[:3])
