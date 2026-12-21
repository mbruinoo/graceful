"""Family F (fold base), L = 1 or 2 (mod 4), L >= 5: a buildable two-port line of T(0,0,L).
r = (L-3)/2 (L odd) or (L-4)/2 (L even); r is odd.  Final line (w = p0):
   [p_{r-1} p_{r-3} ... p2 w] [fold: odd p's of r+2..L descending, p_{r+1}, even p's of r+3..L ascending] A B [p1 p3 ... p_r]
Chain: start p_{r+1} p_r; then repeatedly add the next zigzag dot p_{i-1} (i = smallest index present): alone if
i-1 is even (w counts as even), paired with the next odd fold dot if i-1 is odd (an even fold dot in front of it
goes in alone first); then D(B, next odd fold dot), D(A, next odd fold dot), then the last even fold dot if any.
Every intermediate line is the final line restricted to the dots present."""
def fold_final(L):
    r = (L - 3) // 2 if L % 2 else (L - 4) // 2
    assert r % 2 == 1 and r >= 1
    P = lambda t: 'w' if t == 0 else 'p%d' % t
    left = [P(t) for t in range(r - 1, -1, -2)]
    fold = [P(t) for t in range(L - (L - r) % 2 if False else L, r + 1, -1) if t % 2 == 1] + [P(r + 1)] + \
           [P(t) for t in range(r + 3, L + 1) if t % 2 == 0]
    right = [P(t) for t in range(1, r + 1, 2)]
    return r, left + fold + ['A', 'B'] + right
def fold_order(L):
    """order in which the dots enter: list of steps (each a list of 1 or 2 names); the first step is the start edge"""
    r, final = fold_final(L)
    P = lambda t: 'w' if t == 0 else 'p%d' % t
    steps = [[P(r + 1), P(r)]]; i = r; j = r + 1
    while i > 0:
        z = i - 1
        if z % 2 == 0: steps.append([P(z)]); i = z; continue
        if (j + 1) % 2 == 0: steps.append([P(j + 1)]); j += 1
        steps.append([P(z), P(j + 1)]); i = z; j += 1
    for hub in ('B', 'A'):
        if (j + 1) % 2 == 0: steps.append([P(j + 1)]); j += 1
        steps.append([hub, P(j + 1)]); j += 1
    while j < L: steps.append([P(j + 1)]); j += 1
    return final, steps
def lines_from_order(final, steps):
    present = set(); out = []
    for st in steps:
        present |= set(st); out.append([v for v in final if v in present])
    return out
if __name__ == "__main__":
    import sys
    from lines import tree_par, graceful, ports, compatible
    for L in range(5, int(sys.argv[1]) + 1):
        if L % 4 not in (1, 2): continue
        final, steps = fold_order(L); par = tree_par(L)
        ls = lines_from_order(final, steps)
        ok = all(graceful(l, par) for l in ls) and len(ls[-1]) == L + 3
        pa, pb = ports(final, par, 'A'), ports(final, par, 'B')
        tp = [(ga, gb) for ga in pa for gb in pb if compatible(final, par, ga, gb)]
        print(L, L % 12, "chain ok" if ok else "CHAIN FAILS", "A-ports", pa, "B-ports", pb, "two-port", tp[:3])
