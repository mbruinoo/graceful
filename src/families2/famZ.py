"""Family Z, L = 1 (mod 15): a buildable two-port line of T(1,0,L).
Line: the outside-in zigzag of the path (A, w, p1..pL) (A on slot 0, w on the last slot, p1 on slot 1, p2 next to w,
...), built by end inserts from p_L outward; then one two-leaf step puts x just left of p_{4(L-1)/5} and B just left
of p_{2(L-1)/5}.  (This is the core of family W with k = L and no wrap.)"""
def Z_lines(L):
    assert L % 15 == 1 and L >= 16
    names = ['A', 'w'] + ['p%d' % i for i in range(1, L + 1)]
    M = len(names); final = [None] * M; l, r = 0, M - 1
    for i, v in enumerate(names):
        if i % 2 == 0: final[l] = v; l += 1
        else: final[r] = v; r -= 1
    lines = []
    for j in range(M - 2, -1, -1):          # path from the far end: names[j:], in final order
        sub = set(names[j:]); lines.append([v for v in final if v in sub])
    last = list(final)
    last.insert(last.index('p%d' % (4 * (L - 1) // 5)), 'x1')
    last.insert(last.index('p%d' % (2 * (L - 1) // 5)), 'B')
    lines.append(last)
    return lines
if __name__ == "__main__":
    import sys
    from lines import tree_par, graceful, ports, compatible
    for L in range(16, int(sys.argv[1]) + 1, 15):
        ls = Z_lines(L); par = tree_par(L); final = ls[-1]
        bad = [i for i, l in enumerate(ls) if not graceful(l, par)]
        pa, pb = ports(final, par, 'A'), ports(final, par, 'B')
        tp = [(ga, gb) for ga in pa for gb in pb if compatible(final, par, ga, gb)]
        print(L, "chain ok" if not bad and len(final) == L + 4 else "FAILS %s" % bad[:3], "two-port", tp[:2])
