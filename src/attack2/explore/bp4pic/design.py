# design.py: impose the "four reflections" skeleton on the index problem (bp4 REPORT §3) away
# from the quarter boundaries, and let CP-SAT repair a window of radius W around each multiple of K.
#   usage: python3 design.py K W secs
import sys, json
from ortools.sat.python import cp_model
from landmark import sets


def skeleton(K):
    """the four reflections as maps u -> (part, v); centres chosen in REPORT §2."""
    m = {}
    for u in range(K + 2, 2 * K + 2): m[u] = ("o", 3 * K + 3 - u)        # O1 reflected in its midpoint
    for u in range(2 * K + 5, 3 * K + 3): m[u] = ("o", 5 * K + 8 - u)    # B-tail onto O2, nudged by 1
    for u in range(3 * K + 4, 4 * K + 3): m[u] = ("e", 7 * K + 6 - u)    # E3 reflected in its midpoint
    for u in range(5, K - 1):                                           # E1: two nudged halves
        m[u] = ("e", K + 5 - u) if 2 * u < K + 5 else ("e", K + 3 - u)
    return m


def solve(K, W, secs, workers=4):
    U, Vo, Do, Ve, De = sets(K)
    near = lambda x: min(abs(2 * x - a * K) for a in range(0, 11)) <= 2 * W   # windows around multiples of K/2
    sk = skeleton(K)
    forced = {u: pv for u, pv in sk.items() if not near(u) and u in U}
    assert all(near(u) for u, (p, v) in sk.items() if u in U and v - u not in sets(K)[2 if p == "o" else 4])
    Ur = set(U) - set(forced); Vr = {"o": set(Vo), "e": set(Ve)}; Dr = {"o": set(Do), "e": set(De)}
    for u, (p, v) in forced.items():
        assert v in Vr[p] and v - u in Dr[p], ("skeleton clash", u, p, v)
        Vr[p].remove(v); Dr[p].remove(v - u)
    print("forced", len(forced), "residual sources", len(Ur), sorted(Ur))
    for p in "oe": print(" residual", p, "targets", sorted(Vr[p]), "d", sorted(Dr[p]))
    C = []
    for p in "oe":
        for s in Ur:
            for v in Vr[p]:
                n = 1
                while s + n - 1 in Ur and v + n - 1 in Vr[p]:
                    if all(v + n - 1 - 2 * j - s in Dr[p] for j in range(n)): C.append((p, s, v, n))
                    n += 1
    md = cp_model.CpModel(); x = [md.NewBoolVar("") for _ in C]
    cu = {u: [] for u in Ur}; cv = {(p, w): [] for p in "oe" for w in Vr[p]}; cd = {(p, d): [] for p in "oe" for d in Dr[p]}
    for (p, s, v, n), var in zip(C, x):
        for j in range(n):
            u = s + j; w = v + n - 1 - j
            cu[u].append(var); cv[p, w].append(var); cd[p, w - u].append(var)
    for dct in (cu, cv, cd):
        for k_, l in dct.items():
            if not l: print("uncoverable", k_); return None
            md.AddExactlyOne(l)
    md.Minimize(sum(x))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    st = sv.Solve(md)
    print("K", K, "W", W, sv.StatusName(st), "cands", len(C), "obj", sv.ObjectiveValue() if st in (2, 4) else None, "lb", sv.BestObjectiveBound())
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sol = [c for c, v in zip(C, x) if sv.Value(v)]
        for b in sorted(sol): print("  ", b, "d", b[2] - b[1] - b[3] + 1, "..", b[2] - b[1] + b[3] - 1)
        return sol


if __name__ == "__main__":
    solve(int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), workers=int(sys.argv[4]) if len(sys.argv) > 4 else 2)
