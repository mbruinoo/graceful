# landmark.py: search ONE large K for a cover of the index problem (bp4 REPORT §3) by reversal
# blocks whose four end points (source ends, target ends) all lie within W of a landmark a*h.
# With h large compared to W, such a cover is automatically a linear family (see REPORT.md §5).
#   usage: python3 landmark.py K h W secs [weightmode]
#   Landmarks: the points a*K/h (h = 2: multiples of K/2; h = 4: of K/4).
import sys, json
from ortools.sat.python import cp_model


def sets(K):
    U = [0] + list(range(4, K + 3)) + list(range(K + 4, 3 * K + 3)) + list(range(3 * K + 4, 4 * K + 3))
    Vo = [3, 4] + list(range(K + 2, 2 * K + 2)) + list(range(2 * K + 6, 3 * K + 4))
    Do = sorted(set(range(-K, K + 2)) - {1, 2 - K})
    Ve = list(range(5, K + 1)) + [2 * K + 2, 2 * K + 3, 2 * K + 4] + list(range(3 * K + 4, 4 * K + 3))
    De = sorted(set(range(-K, K + 1)) - {0, -3, K - 2})
    return U, Vo, Do, Ve, De


def runs(xs):
    """maximal intervals of a set -> dict x -> (lo, hi)."""
    xs = sorted(xs); out = {}; i = 0
    while i < len(xs):
        j = i
        while j + 1 < len(xs) and xs[j + 1] == xs[j] + 1: j += 1
        for t in range(i, j + 1): out[xs[t]] = (xs[i], xs[j])
        i = j + 1
    return out


def apruns(ds):
    """maximal step-2 progressions -> dict d -> hi end."""
    S = set(ds); out = {}
    for d in ds:
        e = d
        while e + 2 in S: e += 2
        out[d] = e
    return out


def cands(K, h, W):
    U, Vo, Do, Ve, De = sets(K)
    near = lambda x: min(abs(h * x - a * K) for a in range(0, 4 * h + 3)) <= h * W   # landmarks a*K/h
    lmk = lambda x: min(range(0, 4 * h + 3), key=lambda a: abs(h * x - a * K))
    rU = runs(U); rV = {"o": runs(Vo), "e": runs(Ve)}; aD = {"o": apruns(Do), "e": apruns(De)}
    out = []
    for p in "oe":
        for s in U:
            if not near(s): continue
            smax = rU[s][1]
            for v in rV[p]:
                if not near(v): continue
                vmax = rV[p][v][1]
                for n in range(1, min(smax - s, vmax - v) + 2):
                    if not (near(s + n - 1) and near(v + n - 1)): continue
                    if lmk(s + n - 1) - lmk(s) != lmk(v + n - 1) - lmk(v): continue   # liftable
                    lo = v - s - n + 1
                    if lo in aD[p] and aD[p][lo] >= v - s + n - 1:
                        out.append((p, s, v, n))
    return out


def solve(K, h, W, secs, mode=0, workers=int(__import__("os").environ.get("WORKERS", "4"))):
    U, Vo, Do, Ve, De = sets(K)
    C = cands(K, h, W)
    print("cands", len(C), flush=True)
    md = cp_model.CpModel(); x = [md.NewBoolVar("") for _ in C]
    cu = {u: [] for u in U}; cv = {(p, w): [] for p, L in (("o", Vo), ("e", Ve)) for w in L}
    cd = {(p, d): [] for p, L in (("o", Do), ("e", De)) for d in L}
    for (p, s, v, n), var in zip(C, x):
        for j in range(n):
            u = s + j; w = v + n - 1 - j
            cu[u].append(var); cv[p, w].append(var); cd[p, w - u].append(var)
    for dct in (cu, cv, cd):
        for k_, l in dct.items():
            if not l: print("uncoverable", k_); return "INFEASIBLE", None, None
            md.AddExactlyOne(l)
    hint = __import__("os").environ.get("HINT")
    if hint:
        H = set(tuple(b) for b in json.load(open(hint))["blocks"])
        for c, v in zip(C, x): md.AddHint(v, 1 if c in H else 0)
    if mode == 0: md.Minimize(sum(x))
    else:  # long blocks cost 1, short cost per-cell
        md.Minimize(sum((10 if n > 2 * W + 1 else 1 + n) * v for (p, s, v_, n), v in zip(C, x)))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    st = sv.Solve(md)
    sol = [c for c, v in zip(C, x) if sv.Value(v)] if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None
    return sv.StatusName(st), sol, sv.BestObjectiveBound()


if __name__ == "__main__":
    K, h, W = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); secs = float(sys.argv[4])
    mode = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    st, sol, lb = solve(K, h, W, secs, mode)
    print("K", K, "h", h, "W", W, st, "blocks", len(sol) if sol else None, "lb", lb)
    if sol:
        for b in sorted(sol, key=lambda b: (b[0], b[1])):
            print("  ", b, "src", (b[1], b[1] + b[3] - 1), "tgt", (b[2], b[2] + b[3] - 1), "d", b[2] - b[1] - b[3] + 1, "..", b[2] - b[1] + b[3] - 1)
        json.dump(dict(K=K, h=h, W=W, blocks=sol), open(f"lm_{K}_{h}_{W}" + (f"_m{mode}" if mode else "") + ".json", "w"))
