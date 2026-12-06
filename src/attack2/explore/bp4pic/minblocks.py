# minblocks.py: for one K, cover the index problem (bp4 REPORT §3) by the fewest reversal blocks of
# any length (exact cover of U, V_o, V_e, D_o, D_e).  usage: python3 minblocks.py K secs [minlong]
import sys, json
from ortools.sat.python import cp_model


def sets(K):
    U = [0] + list(range(4, K + 3)) + list(range(K + 4, 3 * K + 3)) + list(range(3 * K + 4, 4 * K + 3))
    Vo = [3, 4] + list(range(K + 2, 2 * K + 2)) + list(range(2 * K + 6, 3 * K + 4))
    Do = sorted(set(range(-K, K + 2)) - {1, 2 - K})
    Ve = list(range(5, K + 1)) + [2 * K + 2, 2 * K + 3, 2 * K + 4] + list(range(3 * K + 4, 4 * K + 3))
    De = sorted(set(range(-K, K + 1)) - {0, -3, K - 2})
    return U, Vo, Do, Ve, De


def cands(K):
    U, Vo, Do, Ve, De = sets(K)
    Us = set(U); V = {"o": set(Vo), "e": set(Ve)}; D = {"o": set(Do), "e": set(De)}
    out = []
    for p in "oe":
        for s in U:
            for v in V[p]:
                n = 1
                while True:
                    # block (s, v, n): u=s+j -> v+n-1-j ; need extend consistently: check all
                    ok = all(s + j in Us and v + j in V[p] for j in range(n))
                    if not ok: break
                    ds = [v + n - 1 - 2 * j - s for j in range(n)]
                    if all(d in D[p] for d in ds): out.append((p, s, v, n))
                    n += 1
    return out


def solve(K, secs, weight=None, workers=4):
    U, Vo, Do, Ve, De = sets(K)
    C = cands(K)
    md = cp_model.CpModel(); x = [md.NewBoolVar("") for _ in C]
    cu = {u: [] for u in U}; cv = {(p, w): [] for p, L in (("o", Vo), ("e", Ve)) for w in L}
    cd = {(p, d): [] for p, L in (("o", Do), ("e", De)) for d in L}
    for (p, s, v, n), var in zip(C, x):
        for j in range(n):
            u = s + j; w = v + n - 1 - j
            cu[u].append(var); cv[p, w].append(var); cd[p, w - u].append(var)
    for dct in (cu, cv, cd):
        for k_, l in dct.items(): md.AddExactlyOne(l)
    md.Minimize(sum(x) if weight is None else sum(weight(c) * v for c, v in zip(C, x)))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    st = sv.Solve(md)
    sol = [c for c, v in zip(C, x) if sv.Value(v)] if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None
    return sv.StatusName(st), sol, len(C), sv.BestObjectiveBound()


if __name__ == "__main__":
    K = int(sys.argv[1]); secs = float(sys.argv[2])
    st, sol, nc, lb = solve(K, secs)
    print("K", K, st, "cands", nc, "blocks", len(sol) if sol else None, "lb", lb)
    if sol:
        for b in sorted(sol): print("  ", b, "d:", b[2] - b[1] - b[3] + 1, "..", b[2] - b[1] + b[3] - 1)
        json.dump(dict(K=K, blocks=sol), open(f"min_{K}.json", "w"))
