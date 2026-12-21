"""Item 2: sorted-gap evolution rule after a T2 insert, and the near-miss repair gap, on every graceful line m <= MMAX."""
import sys
from common import *
from portlemma import graceful_lines
def sorted_gaps(line, E):
    m = len(line); out = {}
    for g in range(m + 1):
        sh = shadow(line, E, g)
        if is_top(sh, m): out[g] = len(sh)
    return out
MM = int(sys.argv[1])
st = dict(inserts=0, rule_mismatch=0, newgap_notport=0, nm_inserts=0, nm_notband=0, nm_noB1=0, nm_repairs=0, nm_repair_fail=0, nm_dist_missing=0)
for m in range(2, MM + 1):
    for line, E in graceful_lines(m):
        SG = sorted_gaps(line, E)
        for g0, k0 in SG.items():
            for v in line:
                h = line.index(v); dist = h + 1 - g0 if g0 <= h else g0 - h
                new = insert(line, g0, 'n'); E2 = E | {frozenset((v, 'n'))}
                if dist == m - k0:                       # T2 insert
                    st['inserts'] += 1
                    assert graceful(new, E2)
                    actual = sorted_gaps(new, E2)
                    hn = new.index(v); covers = lambda gg: min(g0, hn) < gg <= max(g0, hn)   # new-line gap crossed by new bracket
                    pred = {}
                    par_side, far_side = (g0 + 1, g0) if hn > g0 else (g0, g0 + 1)
                    pred[par_side] = k0 + 1; pred[far_side] = k0
                    for g, k in SG.items():
                        if g == g0: continue
                        gn = g if g < g0 else g + 1
                        c = covers(gn)
                        if k < k0 and not c: pred[gn] = k
                        elif k > k0 and c: pred[gn] = k + 1
                        elif k == k0: pred[gn] = k0 + 1 if c else k0
                    if pred != actual:
                        st['rule_mismatch'] += 1
                        if st['rule_mismatch'] < 4: print('MISMATCH', line, sorted(tuple(sorted(e)) for e in E), g0, v, pred, actual)
                    if not (is_port(new, E2, g0, v) and is_port(new, E2, g0 + 1, v)): st['newgap_notport'] += 1
                if dist == m - k0 - 1 and dist >= 1:     # near-miss, first leaf one short
                    st['nm_inserts'] += 1; D = dist
                    L2 = sorted(lengths(new, E2)); want = sorted(list(range(1, m + 1)) + [D]); want.remove(D + 1)
                    if L2 != want: st['nm_notband'] += 1; continue
                    hn = new.index(v); gr = g0 + 1 if hn > g0 else g0      # gap beside the new dot, parent side
                    sh = shadow(new, E2, gr); n = m + 1
                    if sh != sorted([D] + list(range(D + 2, n))): st['nm_noB1'] += 1
                    found = False
                    for u in new:
                        hu = new.index(u); du = hu + 1 - gr if gr <= hu else gr - hu
                        if du == D + 2:
                            found = True; st['nm_repairs'] += 1
                            if not graceful(insert(new, gr, 'q'), E2 | {frozenset((u, 'q'))}): st['nm_repair_fail'] += 1
                    if not found: st['nm_dist_missing'] += 1
    print(m, st, flush=True)
