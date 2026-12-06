# oddsub.py: the "odd subproblem": even shifts handled by the even shuffle block on [2k+5, 4k+2];
# pairs on source {1,2} u [6, 2k+4] \ {Q}, all shifts odd: O = {-k..-1} u {3..k}.
import sys, json, time
from ortools.sat.python import cp_model

def build(k, Q=None, G=None, objfn=None, aE=None):
    N0 = 4 * k + 2
    if aE is None: aE = 2 * k + 5
    EB = set(range(aE, aE + 2 * k - 2))
    F = [t for t in range(-k, k + 1) if t % 2 == 1 and t != 1]
    mins = [x for x in [1, 6] + list(range(7, N0, 2)) if x not in EB]; leaves = [x for x in [2] + list(range(8, N0 + 1, 2)) if x not in EB]
    M = set(range(0, N0 + 1)) - {1, 3, 4, 5} - EB
    md = cp_model.CpModel()
    q = {b: md.NewBoolVar("") for b in range(7, N0, 2) if b + 1 in M and b not in EB}
    if Q is not None:
        for b in q: md.Add(q[b] == int(b == Q))
    md.AddExactlyOne(q.values())
    y = {}
    for b in mins:
        for l in leaves:
            if l <= b or (G and l - b > G): continue
            for t in F:
                if b + t in M and l + t in M: y[b, l, t] = md.NewBoolVar("")
    def S(f): 
        d = {}
        for key, v in y.items():
            for kk in f(key): d.setdefault(kk, []).append(v)
        return d
    byb = S(lambda k_: [k_[0]]); byl = S(lambda k_: [k_[1]]); byt = S(lambda k_: [k_[2]])
    byv = S(lambda k_: [k_[0] + k_[2], k_[1] + k_[2]])
    for b in mins: md.Add(sum(byb.get(b, [])) + (q[b] if b in q else 0) == 1)
    for l in leaves: md.AddExactlyOne(byl.get(l, []))
    for t in F: md.AddExactlyOne(byt.get(t, []))
    for v in M: md.Add(sum(byv.get(v, [])) + (q[v - 1] if v - 1 in q else 0) == 1)
    if objfn: objfn(md, y, q, k)
    return md, y, q

def solve(k, secs, **kw):
    md, y, q = build(k, **kw)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = 4
    st = sv.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return sv.StatusName(st), None, None
    return sv.StatusName(st), sorted(kk for kk, v in y.items() if sv.Value(v)), [b for b, v in q.items() if sv.Value(v)][0]

if __name__ == "__main__":
    for k in [int(a) for a in sys.argv[1].split(",")]:
      for aE in range(7, 2 * k + 6, 2):
        st, prs, Q = solve(k, float(sys.argv[2]), aE=aE)
        print(k, aE, st, "Q", Q, flush=True)
        if prs:
            for b, l, t in prs: print("   ", (b, l, t), "->", (b + t, l + t), "g", l - b)
