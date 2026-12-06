# oddsub2.py: even shuffle block (blocks.even_block) at aE with slot p removed; everything else
# (odd shifts + the freed even shift) solved by CP-SAT on the remaining cells.
import sys, json
from ortools.sat.python import cp_model
from blocks import even_block

def solve(k, aE, prem, secs, workers=4, objfn=None):
    N = 4 * k + 2
    EBl = even_block(aE, k)
    keep = [s for i, s in enumerate(EBl) if i not in prem]
    rem = [s for i, s in enumerate(EBl) if i in prem]
    Fodd = [t for t in range(-k, k + 1) if t % 2 == 1 and t != 1]
    F = Fodd + [s[2] for s in rem]
    usedS = {x for b, l, t in keep for x in (b, l)}
    usedT = {x + t for b, l, t in keep for x in (b, l)}
    if max(usedS | usedT) > N: return "OUT", None, None
    mins = [x for x in [1, 6] + list(range(7, N, 2)) if x not in usedS]
    leaves = [x for x in [2] + list(range(8, N + 1, 2)) if x not in usedS]
    M = set(range(0, N + 1)) - {1, 3, 4, 5} - usedT
    md = cp_model.CpModel()
    q = {b: md.NewBoolVar("") for b in mins if b >= 7 and b + 1 in M}
    md.AddExactlyOne(q.values())
    y = {}
    for b in mins:
        for l in leaves:
            if l <= b: continue
            for t in F:
                if b + t in M and l + t in M: y[b, l, t] = md.NewBoolVar("")
    def S(f):
        d = {}
        for key, v in y.items():
            for kk in f(key): d.setdefault(kk, []).append(v)
        return d
    byb = S(lambda a: [a[0]]); byl = S(lambda a: [a[1]]); byt = S(lambda a: [a[2]]); byv = S(lambda a: [a[0] + a[2], a[1] + a[2]])
    for b in mins: md.Add(sum(byb.get(b, [])) + (q[b] if b in q else 0) == 1)
    for l in leaves: md.AddExactlyOne(byl.get(l, []))
    for t in F: md.AddExactlyOne(byt.get(t, []))
    for v in M: md.Add(sum(byv.get(v, [])) + (q[v - 1] if v - 1 in q else 0) == 1)
    if objfn: objfn(md, y, q, k)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    st = sv.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return sv.StatusName(st), None, None
    prs = sorted(kk for kk, v in y.items() if sv.Value(v))
    return sv.StatusName(st), prs + keep, [b for b, v in q.items() if sv.Value(v)][0]

if __name__ == "__main__":
    k = int(sys.argv[1]); secs = float(sys.argv[2])
    for aE in range(7, 2 * k + 6, 2):
        for p in range(k - 1):
            st, prs, Q = solve(k, aE, {p}, secs)
            if st not in ("INFEASIBLE", "OUT"): print(k, aE, p, even_block(aE, k)[p], st, "Q", Q, flush=True)
