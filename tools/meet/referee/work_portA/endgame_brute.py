"""Brute force for src/endgame/WRITEUP.md section 3.2 (sorted-gap evolution rule) and 3.3 (the near-miss repair gap)
on every graceful line with m <= M dots, every sorted gap, every T2 / one-short insert."""
import sys
from lemma_brute import graceful_lines
def br(slots_edges):
    return slots_edges
def shadow_len(edges, g):  # edges as (lo, hi) slots
    return sorted(h - l for l, h in edges if l < g <= h)
def sorted_gaps(m, edges):
    out = {}
    for g in range(m + 1):
        S = shadow_len(edges, g); k = len(S)
        if S == list(range(m - k, m)): out[g] = k
    return out
def insert(edges, g, parent_slot):
    """new dot at slot g joined to the dot that was on parent_slot"""
    sh = lambda s: s + 1 if s >= g else s
    E = [(sh(l), sh(h)) for l, h in edges]; p = sh(parent_slot)
    E.append((min(g, p), max(g, p))); return E
M = int(sys.argv[1])
st = dict(lines=0, t2=0, mism=0, nm=0, nm_bad=0, nm_withdot=0)
for m in range(2, M + 1):
    for E in graceful_lines(m):
        st['lines'] += 1; SG = sorted_gaps(m, E)
        for g0, k0 in SG.items():
            d = m - k0
            for p in (g0 - d, g0 + d - 1):           # old slot of a dot at distance d from new slot g0
                if not (0 <= p < m): continue
                E2 = insert(E, g0, p); st['t2'] += 1
                assert sorted(h - l for l, h in E2) == list(range(1, m + 1))
                new_bracket = (min(g0, p + (p >= g0)), max(g0, p + (p >= g0)))
                actual = sorted_gaps(m + 1, E2)
                # prediction from the rule
                pred = {}
                par_right = p >= g0
                pred[g0 + 1 if par_right else g0] = k0 + 1; pred[g0 if par_right else g0 + 1] = k0
                for g, k in SG.items():
                    if g == g0: continue
                    gn = g if g < g0 else g + 1
                    cov = new_bracket[0] < gn <= new_bracket[1]
                    if k < k0 and not cov: pred[gn] = k
                    elif k > k0 and cov: pred[gn] = k + 1
                    elif k == k0: pred[gn] = k0 + 1 if cov else k0
                if pred != actual: st['mism'] += 1; print('MISMATCH', m, E, g0, p, pred, actual)
            # near-miss first half: dot at distance D = d - 1 (one short)
            D = d - 1
            if D < 1: continue
            for p in (g0 - D, g0 + D - 1):
                if not (0 <= p < m): continue
                E2 = insert(E, g0, p); st['nm'] += 1
                L2 = sorted(h - l for l, h in E2)
                exp = sorted(list(range(1, m + 1)) + [D]); exp.remove(D + 1)
                assert L2 == exp, 'first half is not the down band (D doubled, D+1 missing)'
                gr = g0 + 1 if p >= g0 else g0          # gap between new dot and its parent
                # hypothetical leaf at gr at distance D+2 from the new slot gr: the lengths it would give
                sh = shadow_len(E2, gr); unsh = [h - l for l, h in E2 if not (l < gr <= h)]
                res = sorted([s + 1 for s in sh] + unsh + [D + 2])
                if res != list(range(1, m + 2)): st['nm_bad'] += 1; print('NO REPAIR', m, E, g0, p)
                # and an actual insert where a dot sits at distance D+2
                n1 = m + 1
                for q in (gr - (D + 2), gr + (D + 2) - 1):
                    if 0 <= q < n1:
                        E3 = insert(E2, gr, q); st['nm_withdot'] += 1
                        assert sorted(h - l for l, h in E3) == list(range(1, m + 2))
print(st)
