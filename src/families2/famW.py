"""Family W (wrap base), L = 25 (mod 30): a buildable two-port line of T(1,0,L).
k = (L-3)/2, t = L-k.  Core = outside-in zigzag of the path (A, w, p1..pk): A on core slot 0, w on the last core slot,
p1 next to A, p2 next to w, ...; then x is put just left of p_{(2L-10)/5} and B just left of p_{(L-5)/5}.
Wrap = outside-in zigzag of p_{k+1}..p_L around the core: p_{k+1} on the far right end, p_{k+2} on the far left end,
p_{k+3} next to p_{k+1}, ...
Chain: start p_k p_{k+1}; then the core dots p_{k-1}, ..., p1, w, A (in path order) and the wrap dots p_{k+2}, ...:
a core dot that lies right of p_k, or a wrap dot on the left, goes in alone; otherwise the next core dot (left of p_k)
and the next wrap dot (right) go in together; after A: D(x, B); then the remaining wrap dots one at a time."""
from famF import lines_from_order
def W_final(L):
    assert L % 30 == 25
    k = (L - 3) // 2; t = L - k
    names = ['A', 'w'] + ['p%d' % i for i in range(1, k + 1)]
    M = len(names); core = [None] * M; l, r = 0, M - 1
    for i, v in enumerate(names):
        if i % 2 == 0: core[l] = v; l += 1
        else: core[r] = v; r -= 1
    core.insert(core.index('p%d' % ((2 * L - 10) // 5)), 'x1')
    core.insert(core.index('p%d' % ((L - 5) // 5)), 'B')
    left, right = [], []
    for i in range(t):
        v = 'p%d' % (k + 1 + i)
        if i % 2 == 0: right.insert(0, v)
        else: left.append(v)
    return k, left + core + right
def W_order(L):
    k, final = W_final(L); pos = {v: i for i, v in enumerate(final)}
    C = ['p%d' % i for i in range(k - 1, 0, -1)] + ['w', 'A']
    U = ['p%d' % i for i in range(k + 2, L + 1)]
    steps = [['p%d' % k, 'p%d' % (k + 1)]]; ci = ui = 0; pk = pos['p%d' % k]
    while ci < len(C):
        if pos[C[ci]] > pk: steps.append([C[ci]]); ci += 1
        elif ui < len(U) and pos[U[ui]] < pk: steps.append([U[ui]]); ui += 1
        else:
            assert ui < len(U)
            steps.append([C[ci], U[ui]]); ci += 1; ui += 1
    steps.append(['x1', 'B'])
    while ui < len(U): steps.append([U[ui]]); ui += 1
    return final, steps
if __name__ == "__main__":
    import sys
    from lines import tree_par, graceful, ports, compatible
    for L in range(25, int(sys.argv[1]) + 1, 30):
        final, steps = W_order(L); par = tree_par(L); ls = lines_from_order(final, steps)
        bad = [i for i, l in enumerate(ls) if not graceful(l, par)]
        pa, pb = ports(final, par, 'A'), ports(final, par, 'B')
        tp = [(ga, gb) for ga in pa for gb in pb if compatible(final, par, ga, gb)]
        print(L, "chain ok" if not bad and len(ls[-1]) == L + 4 else "FAILS at %s" % bad[:3], "two-port", tp[:2], "steps", len(steps))
