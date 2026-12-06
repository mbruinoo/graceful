# repair.py: keep as much of the "four reflections" skeleton as possible.  Every skeleton arc may be
# dropped (only near a multiple of K/2, so the kept pieces stay linear in K); dropped material is
# re-matched by free single arcs that also lie near multiples of K/2.  Minimise the number of free arcs.
#   usage: python3 repair.py K W secs [skeleton-name]
import sys, json
from ortools.sat.python import cp_model
from landmark import sets


def skel_A(K):
    m = {}
    for u in range(K + 2, 2 * K + 2): m[u] = ("o", 3 * K + 3 - u)        # S1: O1 reflected in its midpoint
    for u in range(2 * K + 5, 3 * K + 3): m[u] = ("o", 5 * K + 8 - u)    # S2: B-tail onto O2, nudged by 1
    for u in range(3 * K + 4, 4 * K + 3): m[u] = ("e", 7 * K + 6 - u)    # S3: E3 reflected in its midpoint
    for u in range(5, K - 1):                                           # S4: E1 in two nudged halves
        m[u] = ("e", K + 5 - u) if 2 * u < K + 5 else ("e", K + 3 - u)
    return m


SKELS = {"A": skel_A}


def solve(K, W, secs, skel="A", workers=4, extra=None):
    U, Vo, Do, Ve, De = sets(K)
    Us = set(U); V = {"o": set(Vo), "e": set(Ve)}; Dd = {"o": set(Do), "e": set(De)}
    near = lambda x: min(abs(2 * x - a * K) for a in range(0, 11)) <= 2 * W
    sk = SKELS[skel](K)
    arcs = {}   # (u, p, v) -> (var, cost)
    md = cp_model.CpModel()
    fixed = []
    for u, (p, v) in sk.items():
        ok = u in Us and v in V[p] and (v - u) in Dd[p]
        if not ok:
            if not near(u): raise ValueError(f"defect away from landmarks at u={u}")
            continue
        if near(u): arcs[u, p, v] = (md.NewBoolVar(""), 0)
        else: fixed.append((u, p, v))
    fu = {u for u, p, v in fixed}; fv = {(p, v) for u, p, v in fixed}; fd = {(p, v - u) for u, p, v in fixed}
    for u in U:
        if u in fu or not near(u): continue
        for p in "oe":
            for v in V[p]:
                if (p, v) in fv or not near(v) or (p, v - u) in fd or (v - u) not in Dd[p]: continue
                if (u, p, v) not in arcs: arcs[u, p, v] = (md.NewBoolVar(""), 1)
    cu = {}; cv = {}; cd = {}
    for (u, p, v), (b, c) in arcs.items():
        cu.setdefault(u, []).append(b); cv.setdefault((p, v), []).append(b); cd.setdefault((p, v - u), []).append(b)
    need_u = [u for u in U if u not in fu]; need_v = [(p, v) for p in "oe" for v in V[p] if (p, v) not in fv]
    need_d = [(p, d) for p in "oe" for d in Dd[p] if (p, d) not in fd]
    for key, dct in [(k_, cu) for k_ in need_u] + [(k_, cv) for k_ in need_v] + [(k_, cd) for k_ in need_d]:
        if key not in dct: print("uncoverable", key); return None
        md.AddExactlyOne(dct[key])
    md.Minimize(sum(c * b for b, c in arcs.values()))
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    st = sv.Solve(md)
    print("K", K, "W", W, "skel", skel, sv.StatusName(st), "arcs", len(arcs), "obj", sv.ObjectiveValue() if st in (2, 4) else None, "lb", sv.BestObjectiveBound(), flush=True)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    chosen = sorted(a for a, (b, c) in arcs.items() if sv.Value(b))
    kept = sorted(fixed + [a for a in chosen if arcs[a][1] == 0])
    free = [a for a in chosen if arcs[a][1] == 1]
    dropped = sorted(a for a, (b, c) in arcs.items() if c == 0 and not sv.Value(b))
    print("free arcs:"); [print("   ", u, p, v, "d", v - u) for u, p, v in free]
    print("dropped skeleton arcs:"); [print("   ", u, p, v, "d", v - u) for u, p, v in dropped]
    return kept, free, dropped


if __name__ == "__main__":
    K, W, secs = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    sk = sys.argv[4] if len(sys.argv) > 4 else "A"
    r = solve(K, W, secs, sk)
    if r: json.dump(dict(K=K, W=W, skel=sk, kept=r[0], free=r[1], dropped=r[2]), open(f"rep_{sk}_{K}_{W}.json", "w"))
