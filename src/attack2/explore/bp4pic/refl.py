# refl.py: the "four reflected quarters" model.  Quarter q = [qK, (q+1)K] carries target part
# PART[q] (e, o, o, e).  Its left half and its right half are each reflected, u -> sigma - u, with a
# mirror sum sigma = (2q+1)K + delta (delta chosen by the solver per half).  Away from the
# multiples of K/2 every arc MUST follow its half's reflection; within W of a multiple of K/2 an arc
# may follow it (cost 0) or be any other valid arc (cost 1 = one repair cell).  Minimise repairs.
#   usage: python3 refl.py K W secs [dmin dmax]
import sys, json, os
from ortools.sat.python import cp_model
from landmark import sets

PART = "eooe"


def solve(K, W, secs, dmin=-6, dmax=8, workers=4):
    U, Vo, Do, Ve, De = sets(K)
    Us = set(U); V = {"o": set(Vo), "e": set(Ve)}; Dd = {"o": set(Do), "e": set(De)}
    near = lambda x: min(abs(2 * x - a * K) for a in range(0, 11)) <= 2 * W
    half = lambda u: min(7, max(0, (2 * u) // K))            # 0..7: half-quarter index
    md = cp_model.CpModel()
    y = {(h, dl): md.NewBoolVar("") for h in range(8) for dl in range(dmin, dmax + 1)}
    for h in range(8): md.AddExactlyOne([y[h, dl] for dl in range(dmin, dmax + 1)])
    sig = lambda h, dl: (h // 2 * 2 + 1) * K + dl
    x = {}; cost = []
    def X(u, p, v):
        if (u, p, v) not in x: x[u, p, v] = md.NewBoolVar("")
        return x[u, p, v]
    for u in U:
        h = half(u); p = PART[h // 2]
        if not near(u):
            for dl in range(dmin, dmax + 1):
                v = sig(h, dl) - u
                if v in V[p] and (v - u) in Dd[p]: md.AddImplication(y[h, dl], X(u, p, v))
                else: md.Add(y[h, dl] == 0)
            # an interior arc must follow the reflection: exactly the arcs X created above
        else:
            for q in "oe":
                for v in V[q]:
                    if near(v) and (v - u) in Dd[q]: X(u, q, v)
            for dl in range(dmin, dmax + 1):
                v = sig(h, dl) - u
                if v in V[p] and (v - u) in Dd[p]: X(u, p, v)      # following arcs may leave the window
                if (u, p, v) in x:
                    z = md.NewBoolVar(""); md.AddImplication(z, x[u, p, v]); md.AddImplication(z, y[h, dl]); cost.append(-z)
            cost.append(sum(x[a] for a in x if a[0] == u))
    cu = {}; cv = {}; cd = {}
    for (u, p, v), b in x.items():
        cu.setdefault(u, []).append(b); cv.setdefault((p, v), []).append(b); cd.setdefault((p, v - u), []).append(b)
    for u in U: md.AddExactlyOne(cu.get(u, []))
    for p in "oe":
        for v in V[p]: md.AddExactlyOne(cv.get((p, v), []))
        for d in Dd[p]: md.AddExactlyOne(cd.get((p, d), []))
    hf = os.environ.get("HINTFAM")
    if hf:
        from lift import expand
        F = json.load(open(hf)); sol = set(expand(F["blocks"], (K - F["K0"]) // F["D"]))
        for a, b in x.items(): md.AddHint(b, 1 if a in sol else 0)
        for (h, dl), b in y.items():
            md.AddHint(b, 1 if any(half(u) == h and u + v == sig(h, dl) and p == PART[h // 2] and not near(u) for u, p, v in sol) else 0)
    md.Minimize(sum(cost))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    st = sv.Solve(md)
    print("K", K, "W", W, sv.StatusName(st), "vars", len(x), "repairs", sv.ObjectiveValue() if st in (2, 4) else None, "lb", sv.BestObjectiveBound(), flush=True)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    dl = {h: [d for d in range(dmin, dmax + 1) if sv.Value(y[h, d])][0] for h in range(8)}
    arcs = sorted(a for a, b in x.items() if sv.Value(b))
    follow = lambda u, p, v: p == PART[half(u) // 2] and u + v == sig(half(u), dl[half(u)])
    rep = [a for a in arcs if not follow(*a)]
    print("mirror sums sigma = (2q+1)K + delta, delta per half:", dl)
    print("repairs:"); [print("   ", u, p, v, "d", v - u) for u, p, v in rep]
    return dict(K=K, W=W, delta=dl, arcs=arcs, repairs=rep)


if __name__ == "__main__":
    K, W, secs = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    a = [int(t) for t in sys.argv[4:6]] if len(sys.argv) > 5 else [-6, 8]
    r = solve(K, W, secs, a[0], a[1])
    if r: json.dump(r, open(f"refl_{K}_{W}.json", "w"))
