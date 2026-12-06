# idx.py: the index-space form of the frame problem (see REPORT): K = (k-1)/2, k = 2K+1.
#   U   = {0} u [4, K+2] u [K+4, 3K+2] u [3K+4, 4K+2]           (source dominoes u = (b-1)/2)
#   V_o = {3,4} u [K+2, 2K+1] u [2K+6, 3K+3]                     (anti targets  v = y/2)
#   D_o = [-K, K+1] \ {1, 2-K}                                     (odd shift t = 2d-1)
#   V_e = [5, K] u [2K+2, 2K+4] u [3K+4, 4K+2]                   (aligned targets v = (y-1)/2)
#   D_e = [-K, K] \ {0, -3, K-2}                                   (even shift t = 2d)
# Find U = U_o + U_e and bijections U_o -> V_o, U_e -> V_e with displacement sets D_o, D_e.
import sys
from ortools.sat.python import cp_model


def sets(K):
    U = [0] + list(range(4, K + 3)) + list(range(K + 4, 3 * K + 3)) + list(range(3 * K + 4, 4 * K + 3))
    Vo = [3, 4] + list(range(K + 2, 2 * K + 2)) + list(range(2 * K + 6, 3 * K + 4))
    Do = sorted(set(range(-K, K + 2)) - {1, 2 - K})
    Ve = list(range(5, K + 1)) + [2 * K + 2, 2 * K + 3, 2 * K + 4] + list(range(3 * K + 4, 4 * K + 3))
    De = sorted(set(range(-K, K + 1)) - {0, -3, K - 2})
    return U, Vo, Do, Ve, De


def solve(K, fixed=(), secs=60, workers=4, objfn=None):
    """fixed: list of (u, part, v) with part in 'o','e'."""
    U, Vo, Do, Ve, De = sets(K)
    md = cp_model.CpModel(); x = {}
    for part, V, D in (("o", Vo, Do), ("e", Ve, De)):
        Ds = set(D)
        for u in U:
            for v in V:
                if v - u in Ds: x[u, part, v] = md.NewBoolVar("")
    for u in U: md.AddExactlyOne([b for (uu, p, v), b in x.items() if uu == u])
    for part, V, D in (("o", Vo, Do), ("e", Ve, De)):
        for v in V: md.AddExactlyOne([b for (u, p, vv), b in x.items() if p == part and vv == v])
        for d in D: md.AddExactlyOne([b for (u, p, v), b in x.items() if p == part and v - u == d])
    for key in fixed: md.Add(x[key] == 1)
    if objfn: objfn(md, x, K)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    st = sv.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return sv.StatusName(st), None
    return sv.StatusName(st), sorted(k_ for k_, b in x.items() if sv.Value(b))


def to_cells(K, sol):
    """index solution -> list of domino pairs (b, b+1, t)."""
    out = []
    for u, p, v in sol:
        b = 2 * u + 1
        y = 2 * v if p == "o" else 2 * v + 1
        out.append((b, b + 1, y - b))
    return out


def rev_obj(md, x, K):
    """reward reversal adjacency: u -> v and u+1 -> v-1 in the same part."""
    zs = []
    for (u, p, v), b in x.items():
        if (u + 1, p, v - 1) in x:
            z = md.NewBoolVar(""); md.AddImplication(z, b); md.AddImplication(z, x[u + 1, p, v - 1]); zs.append(z)
    md.Maximize(sum(zs))


if __name__ == "__main__":
    for K in [int(a) for a in sys.argv[1].split(",")]:
        st, sol = solve(K, secs=float(sys.argv[2]), objfn=rev_obj if len(sys.argv) > 3 else None)
        print(K, st)
        if sol:
            for part in "oe":
                print("  ", part, " ".join(f"{u}>{v}({v-u})" for u, p, v in sol if p == part))
