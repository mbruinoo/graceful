"""Is there a local '+3' surgery?  Given a block H (offset T, j legs, split S), find a block at offset T with
j+3 legs and split S+3 that keeps as many legs as possible of shift(H, S, 3) (new labels S+1..S+3 and the
three new top labels).  Prints the legs that had to change."""
import sys
from ortools.sat.python import cp_model
from core import check, is_split, shift, eqs
from caps import graph_to_legs
import rule

def best(T, H, S, time=120, extra_split=True):
    j = len(H) + 3; lo, hi = T+1, T+2*j; S2 = S+3
    old = set(shift(H, S, 3))
    M = cp_model.CpModel(); e = {}
    for u in range(lo, hi+1):
        for v in range(lo, hi+1):
            if u == v: continue
            x = abs(u-v)
            if x < lo or x > hi or x >= u: continue
            eq = (v, x, u) if v < u else (u, x, v)
            if extra_split and (eq[0] > S2) + (eq[1] > S2) != (eq[2] > S2): continue
            e[u, v] = M.NewBoolVar("")
    byx = {}
    for (u, v), var in e.items(): byx.setdefault(abs(u-v), []).append(var)
    for z in range(lo, hi+1):
        asin = [e[z, v] for v in range(lo, hi+1) if (z, v) in e]
        asout = [e[u, z] for u in range(lo, hi+1) if (u, z) in e]
        M.AddExactlyOne(asin + asout); M.Add(sum(byx.get(z, [])) == sum(asout))
    keep = [e[l] for l in old if l in e]
    M.Maximize(sum(keep))
    Sv = cp_model.CpSolver(); Sv.parameters.max_time_in_seconds = time; Sv.parameters.num_workers = 4
    r = Sv.Solve(M)
    L = sorted(l for l, var in e.items() if Sv.Value(var))
    return L, old, Sv.StatusName(r)

if __name__ == "__main__":
    c, T = int(sys.argv[1]), int(sys.argv[2])
    H = graph_to_legs(rule.cap(c, T)); dd = rule.CAP_DATA[c]['dd']
    # make it contiguous: high labels (> 2T+dd) moved down by T  (cap is gap-independent)
    H = [(u - T if u > 2*T+dd else u, v - T if v > 2*T+dd else v) for u, v in H]
    S = 2*T + dd
    assert check(T, H) and is_split(H, S), "not a contiguous split block"
    L, old, st = best(T, H, S)
    assert check(T, L) and is_split(L, S+3)
    gone = sorted(old - set(L)); new = sorted(set(L) - old)
    print(f"cap_{c} at T={T}: {st}, kept {len(old)-len(gone)} of {len(old)}; removed {gone}; added {new}")
