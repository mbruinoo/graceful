"""U3 bijections, Prop A0 (example and identity), Prop N2 parity count,
Prop B1 algebra, Prop B2 hypothesis tested by CP-SAT."""
import sys
from fractions import Fraction as F
from core import *
from test_u1 import placements  # noqa (runs test_u1 once on import; cheap)

# ---- U3
for r in range(0, 1000):
    for full in (True, False):
        sh = [t for t in range(-r, r + 1) if full or t != 0]
        if not sh:
            continue
        k = len(sh)
        S = [u3(t, r, full) for t in sh]
        assert sorted(a for a, b in S) == list(range(1, k + 1))
        assert sorted(b for a, b in S) == list(range(1, k + 1))
        assert all(b - a == t for (a, b), t in zip(S, sh))
print("U3: full r=0..999 and punctured r=1..999 are bijections with pi-sigma=t")

# ---- A0 example B(2,1,1)
P = [[9, 4, [5, 7]], [10, 3, [1]], [8, 2, [6]]]
print("A0 example B(2,1,1):", check(P, [2, 1, 1]))


def a0_identity(P):
    J = len(P); S = sum(len(s[2]) for s in P); m = 2 * J + S
    mids = sorted(s[0] for s in P)
    if mids != list(range(m - J + 1, m + 1)):
        return None
    if sorted(abs(s[0] - s[1]) for s in P) != list(range(S + 1, S + J + 1)):
        return None
    D = sum(s[1] - l for s in P for l in s[2] if l < s[1])
    lhs = sum(len(s[2]) * (s[1] - J) for s in P)
    assert lhs == 2 * D - J * (J - 1) // 2
    return True


n = 0
for sizes in [(2, 1, 1), (2, 2, 1), (3, 1, 1), (3, 2, 1), (1, 1, 1, 1), (2, 1, 1, 1), (2, 2, 2), (3, 3, 1), (4, 2, 1)]:
    for P in placements(list(sizes)):
        if a0_identity(P):
            n += 1
print("A0 identity holds on all %d layered growth placements found" % n)

# ---- N2 parity: at a seam with all hubs odd, q >= J-2
cnt = 0
for sizes in [(1, 1, 1), (2, 1, 1), (2, 2, 1), (2, 2, 2), (3, 1, 1), (3, 2, 1), (1, 1, 1, 1), (2, 1, 1, 1), (2, 2, 1, 1)]:
    J = len(sizes)
    for P in placements(list(sizes)):
        if all(s[1] % 2 for s in P):
            for p, t in seams(P):
                q = sum(1 for s in P if s[0] <= p)
                qodd = sum(1 for s in P if s[0] <= p and s[0] % 2)
                assert p // 2 + qodd == (p - J + q + 1) // 2
                assert q >= J - 2
                cnt += 1
print("N2 parity identity and q>=J-2 hold on %d seams with all hubs odd" % cnt)

# ---- B1 algebra, exact rationals over a grid
for J in range(1, 12):
    for B in range(1, 8):
        for M in range(1, 8):
            K = J * B; m = J + K + K * M
            smid = sum(range(m - J + 1, m + 1))
            SH = B * smid - sum(K * M + k for k in range(1, K + 1))
            assert SH == F(K * (K + J), 2)
            twoD = F(K * M * (K * M + 1), 2) - sum(range(1, K * M + K + 1)) + (M + 1) * SH
            assert twoD == F(K, 2) * ((J - 1) - M * J * (B - 1))
print("B1: Sigma H = K(K+J)/2 and 2D formula verified for J<=11, B<=7, M<=7")

# ---- B2 by CP-SAT
from ortools.sat.python import cp_model


def b2(J, B, M, one_per_hub, growth, sum_h_k2=False):
    K = J * B; m = J + K + K * M
    md = cp_model.CpModel()
    lab = lambda: md.NewIntVar(1, m, "")
    mids = [lab() for _ in range(J)]
    hubs = [[lab() for _ in range(B)] for _ in range(J)]
    leaves = [[[lab() for _ in range(M)] for _ in range(B)] for _ in range(J)]
    allv = mids + [h for r in hubs for h in r] + [l for r in leaves for x in r for l in x]
    md.AddAllDifferent(allv)
    lens = []
    def L(a, b):
        v = md.NewIntVar(1, m, ""); md.AddAbsEquality(v, a - b); lens.append(v); return v
    low = []  # booleans: leaf in [1,2K]
    for i in range(J):
        cm = mids[i]; lens.append(cm)
        for j in range(B):
            mh = L(mids[i], hubs[i][j])
            md.Add(hubs[i][j] <= 2 * K)
            for t in range(M):
                lh = L(hubs[i][j], leaves[i][j][t])
                bb = md.NewBoolVar("")
                md.Add(leaves[i][j][t] <= 2 * K).OnlyEnforceIf(bb)
                md.Add(leaves[i][j][t] > 2 * K).OnlyEnforceIf(bb.Not())
                md.Add(lh <= K).OnlyEnforceIf(bb)
                md.Add(lh > K).OnlyEnforceIf(bb.Not())
                low.append((i, j, bb))
                if growth:
                    md.Add(lh < mh)
            if growth:
                md.Add(mh < cm)
    md.AddAllDifferent(lens)
    md.Add(sum(b for _, _, b in low) == K)
    if one_per_hub:
        for i in range(J):
            for j in range(B):
                md.Add(sum(b for (a, c, b) in low if (a, c) == (i, j)) == 1)
    if sum_h_k2:
        md.Add(sum(h for r in hubs for h in r) == K * K)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 120; s.parameters.num_workers = 2
    st = s.Solve(md)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        P = []
        for i in range(J):
            for j in range(B):
                pass
        sol = dict(mids=[s.Value(x) for x in mids], hubs=[[s.Value(h) for h in r] for r in hubs],
                   leaves=[[[s.Value(l) for l in x] for x in r] for r in leaves])
        return sol
    return s.StatusName(st)


if len(sys.argv) > 1:
    for (J, B, M) in [(2, 2, 1), (2, 2, 2), (2, 2, 3), (3, 2, 2), (2, 3, 2), (3, 2, 1)]:
        for oph in (False, True):
            for g in (False, True):
                print("B2", (J, B, M), "one/hub" if oph else "any", "growth" if g else "graceful",
                      b2(J, B, M, oph, g))
