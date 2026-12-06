# Probes just outside the hypotheses of Theorems F and G, and the J=2 mod 4, M=1 seam claim.
from t4_rules import *
from t3_reach import bases, reach

def P(*a): print(*a, flush=True)

# (1) J = 2 mod 4, M = 1 (Thm 20.11 base): any seam with p < m ?
bad = []
for J in range(10, 403, 4):
    st = base_stems(J, 1); m = 3 * J
    sm = [s for s in seams(st) if s[0] < m]
    if sm: bad.append((J, sm))
P('J=2 mod 4, M=1, J=10..402: bases with a seam p<m:', bad)

# (2) Theorem F: method outside hypotheses.  For each vector with sizes>=2 in range that is NOT
#     F-eligible, try the stated rows anyway (R_N for odd N, Y_N for even N>=4) and record whether a
#     row leaves F; and compute exact deal reach.
for J, hi in ((10, 5), (14, 4)):
    k = J // 2
    stats = Counter()
    for v in vectors(J, 2, hi):
        if thmF_case(J, v): continue
        vs, n, N = profile(v)
        a, b = reach(J, v, bases(J))
        # classify why not eligible
        why = []
        for j, x in enumerate(N[:-1]):
            if x == 2: why.append('N=2' + ('(first,odd gap)' if j == 0 else '(not first)'))
            elif x % 2 and x > k: why.append('odd N>k')
            elif x % 2 == 0 and x > k - 1: why.append('even N>k-1')
        mixed = any(x % 2 for x in N[:-1]) and any(x % 2 == 0 and x != 2 for x in N[:-1])
        if mixed: why.append('mixed parity')
        stats[(tuple(sorted(set(why))), 'reach' if a else 'no-reach')] += 1
    P('F probe J=%d sizes 2..%d (non-eligible vectors):' % (J, hi))
    for key, c in sorted(stats.items()): P('   ', key, c)

# boundary: rows at the edge of F
for J in (10, 14, 18):
    k = J // 2; F = set(range(-(k + 1), k + 1)) - {-k, -1}
    edge = {'R_k': reversal(k), 'R_k+2': reversal(k + 2), 'Y_k-1': Y(k - 1) if k - 1 >= 4 else None,
            'Y_k+1': Y(k + 1)}
    P('J=%d' % J, {nm: (set(jumps(r)) <= F) for nm, r in edge.items() if r})

# (3) Theorem G: N_{r-1} = J-3 or J-2 (just outside); exact reach on the M=1 base only
for J, hi in ((7, 5), (11, 3)):
    B1 = [b for b in bases(J) if b[1] == 1]
    stats = Counter()
    for v in vectors(J, 1, hi):
        vs, n, N = profile(v)
        if vs[-1] != 1 or thmG_ok(J, v): continue
        nest = True; so = False
        for x in N[:-1]:
            if x % 2: so = True
            elif so: nest = False
        a, b = reach(J, v, B1)
        tag = ('nested' if nest else 'not nested', 'N_{r-1}=%d' % (N[-2] - J) if len(N) > 1 else '')
        stats[(tag, 'reach' if a else 'no-reach')] += 1
    P('G probe J=%d sizes 1..%d, v_r=1, non-eligible:' % (J, hi))
    for key, c in sorted(stats.items()): P('   ', key, c)
