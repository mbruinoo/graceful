# Claim A: lobster2/PROOF.txt §1 Lemma S, checked on every graceful tree placement with m <= M,
# every usable gap g (0..m+1, end gaps included), every existing receiver X, both next gaps.
import sys; from common import *
M = int(sys.argv[1]) if len(sys.argv) > 1 else 7
cnt = 0; bad = 0
for m in range(0, M + 1):
    pls = [[]] if m == 0 else all_placements(m)
    for E in pls:
        for g in range(0, m + 2):
            r = usable(m, E, g)
            if r is None: continue
            # stacks: left = labels g-1..0 (depth 1 = g-1), right = g..m (depth 1 = g)
            L, R = g - r, g + r - 1
            assert (L < 0 or g - L == r) and (R > m or R - g + 1 == r)
            sl, sr = g, m - g + 1
            idx = {'L': L, 'R': m - R}           # bottom indices (left: label; right: m - label)
            for X, lab in (('L', L), ('R', R)):
                if not (0 <= lab <= m): continue
                E2 = insert(m, E, g, lab); m2 = m + 1
                assert graceful(m2, E2)
                for nxt in (g, g + 1):
                    cnt += 1; ok = True
                    r2 = usable(m2, E2, nxt)
                    ok &= r2 is not None
                    newside = 'L' if nxt == g + 1 else 'R'             # (a)
                    ok &= (g < nxt) == (newside == 'L')
                    cross = newside != X
                    ok &= r2 == (r if cross else r + 1)                # (b)
                    # (a) old vertices keep stack and order: new left stack labels nxt-1..0, right nxt..m2
                    old = lambda z: z if z < g else z - 1            # P'-label -> P-label (z != g)
                    leftP = [old(z) for z in range(nxt - 1, -1, -1) if z != g]
                    rightP = [old(z) for z in range(nxt, m2 + 1) if z != g]
                    ok &= leftP == list(range(g - 1, -1, -1)) and rightP == list(range(g, m + 1))
                    # (c) bottom indices of the new receivers
                    L2, R2 = nxt - r2, nxt + r2 - 1
                    i2 = {'L': L2, 'R': m2 - R2}
                    O = 'R' if X == 'L' else 'L'
                    ok &= i2[X] == idx[X]
                    ok &= i2[O] == idx[O] + (1 if cross else -1)
                    # X itself is again the receiver on its side (same vertex)
                    xlab2 = lab if lab < g else lab + 1
                    ok &= (L2 if X == 'L' else R2) == xlab2
                    if not ok:
                        bad += 1
                        if bad < 5: print('BAD', m, E, g, X, nxt)
print(f'Lemma S: m<= {M}: {cnt} (placement, gap, receiver, next gap) cases, {bad} bad')
