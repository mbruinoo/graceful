# bottom.py -- the "bottom pairing" problem for A = 3 on top of A = 2 hub-set data.
# Given hubs h_i (hub set H of the allJ hub-set rule, uh_i = h_i + J - 1), find
#   u1 : a permutation of [0, J-1]   (v1 co-labels),
#   (b2_i < bf_i) : a partition of [1, 2J] into pairs, one per hub,
# with the 3J co-lengths u1_i + b2_i, uh_i + b2_i, uh_i + bf_i exactly [J, 4J-1].
#   python3 bottom.py J [secs] [mode]     mode: free | split (u1+b2 in [J,2J-1])
import sys
sys.path.insert(0, "../allJ")
from ortools.sat.python import cp_model
import allj

def hubs(J):
    fn = {0: allj.pairs_0mod4, 1: allj.pairs_1mod4, 3: allj.pairs_3mod4, 2: allj.pairs_2mod4}[J % 4]
    slot, leaf = fn(J)
    return slot, leaf

def solve(J, H, secs=60, split=False, extra=None):
    md = cp_model.CpModel()
    n = len(H)
    u1 = [md.NewIntVar(0, J - 1, "") for _ in H]
    b2 = [md.NewIntVar(1, 2 * J, "") for _ in H]
    bf = [md.NewIntVar(1, 2 * J, "") for _ in H]
    md.AddAllDifferent(u1); md.AddAllDifferent(b2 + bf)
    co = []
    for i, h in enumerate(H):
        uh = h + J - 1
        md.Add(b2[i] < bf[i])
        co += [u1[i] + b2[i], uh + b2[i], uh + bf[i]]
        if split: md.Add(u1[i] + b2[i] <= 2 * J - 1)
    cv = []
    for c in co:
        v = md.NewIntVar(J, 4 * J - 1, ""); md.Add(v == c); cv.append(v)
    md.AddAllDifferent(cv)
    if extra: extra(md, u1, b2, bf)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    if r == cp_model.INFEASIBLE: return "infeasible"
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return [(h, s.Value(u1[i]), s.Value(b2[i]), s.Value(bf[i])) for i, h in enumerate(H)]

if __name__ == "__main__":
    J = int(sys.argv[1]); secs = float(sys.argv[2]) if len(sys.argv) > 2 else 60
    split = len(sys.argv) > 3 and sys.argv[3] == "split"
    slot, leaf = hubs(J)
    H = sorted(slot)
    r = solve(J, H, secs, split)
    print(J, "H=", H, r if not isinstance(r, list) else "")
    if isinstance(r, list):
        for t in r: print("   h=%d u1=%d b2=%d bf=%d" % t)
