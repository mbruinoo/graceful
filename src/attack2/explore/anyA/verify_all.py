# verify_all.py -- re-check everything claimed in the hand-back.
import glob
from fractions import Fraction as Fr
import core as C, identity as I
from found_cores import CORES

# 1. found cores: hypotheses + tree definition for M = q..q+40
for J, A, q, cr in CORES:
    h = C.hyp(J, A, q, cr)
    t = {C.check_tree(J, A, M, C.lift(J, A, q, cr, M)) for M in range(q, q + 41)}
    print("core J=%d A=%d q=%d: hyp %s, trees %s, Dn %s predicted %s" % (J, A, q, h, t, I.down(J, A, q, cr)[0], I.predicted(J, A, q, cr)))
# 2. downward-length identity on all stored cores
files = sorted(glob.glob("../stems3/certs_*.jsonl")) + ["../../referee_stems_M/certs_A3q1_mixed.jsonl"]
print("stored cores: identity (any sides) holds on", I.check_all(files))
# 3. the closed form of the hole bound against direct evaluation
def direct(A, J):
    a = A // 2
    if A % 2 == 0:
        Pb = Fr(a * (a + 1) * J * J, 2); W = (a + 1) * J - 1; hmin = (a - 1) * J + 1
        holes = Fr(W * (W + 1), 2) - Pb
    else:
        B = a * J; K = A * J; Sh = J * ((a + 1) * J - 1)
        Pt = Fr(K * (K - 1), 4) + Fr(Sh, 2) - Fr(B * (B + 1), 2); W = (a + 2) * J - 2; hmin = a * J
        holes = Fr(W * (W + 1), 2) - Pt
    return Fr(A * J * (J - 1), 8) >= (J - 1) * hmin - holes
bad = [(A, J) for A in range(1, 41) for J in range(2, 301) if direct(A, J) != (((12 - A) * J - 8) >= 0)]
print("hole bound closed form ((12-A)J-8)(J-1) >= 0 agrees with direct sums for A<=40, 2<=J<=300:", not bad, bad[:5])

# 4. even A with n opposite leaves: Dn - Pb <= [aJ(J-1) - 2a(a+1)J^2 + n((a+1)J-1)]/4 and the hole bound give
#    ((6-a)J-4)(J-1) + n((a+1)J-1) >= 0  (when s >= J-1).  Compare with direct evaluation.
ok = True
for a in range(1, 20):
    for J in range(2, 60):
        W = (a + 1) * J - 1
        for n in range(0, 3 * J):
            lhs = a * J * (J - 1) - 2 * a * (a + 1) * J * J + n * ((a + 1) * J - 1)
            rhs = 4 * ((J - 1) * ((a - 1) * J + 1)) - 2 * W * (W + 1)
            ok &= (lhs >= rhs) == (((6 - a) * J - 4) * (J - 1) + n * ((a + 1) * J - 1) >= 0)
print("opposite-leaf bound closed form agrees:", ok)
# 5. negative control for the tree checker
J, A, q, cr = CORES[0]
st = C.lift(J, A, q, cr, 3); pl, ll = st[0]; st[0] = (pl, [ll[1], ll[0]] + ll[2:])
st2 = [(list(p), list(l)) for p, l in C.lift(J, A, q, cr, 3)]; st2[0][1][0], st2[1][1][0] = st2[1][1][0], st2[0][1][0]
print("negative control (leaves swapped between hubs):", C.check_tree(J, A, 3, st2))
