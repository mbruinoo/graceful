# tmpl.py -- generic template search for uniform core data of S(J,A,M) (Core Lemma, REPORT.md) valid for a
# whole residue class J = B*s + r at once.  B blocks of size s + eps_b (eps_b in {-1,0,1}) plus S singletons.
# Every coordinate of stem j in block b is c0 + c1*s + c2*j (singletons: c0 + c1*s).  Leaf sides are fixed:
# nsame leaves on the hub's side, q - nsame opposite.  Solved simultaneously for several s.
#   python3 tmpl.py A q tau nsame B r S s1,s2,.. [secs] [c1max] [c0max]
import sys, json
from ortools.sat.python import cp_model

def keys(A, q): return ["c%d" % k for k in range(1, A + 1)] + ["f%d" % t for t in range(q)] + ["d"]

def build(A, q, tau, nsame, B, r, S, svals, c1max=12, c0max=12, c2max=2, extra=None):
    beta = A + q - tau; hub_top = A % 2 == 1
    K = keys(A, q)
    md = cp_model.CpModel(); T = {}
    for b in range(B + S):
        for k in K:
            T[b, k] = (md.NewIntVar(-c0max, c0max, ""), md.NewIntVar(-c1max, c1max, ""),
                       md.NewIntVar(-c2max, c2max, "") if b < B else None)
    eps = [md.NewIntVar(-1, 1, "") for b in range(B)]
    md.Add(sum(eps) + S == r)
    dummy = [10 ** 6]
    def perm(items, lo, hi):
        ys = []
        for pres, e in items:
            if pres is None:
                y = md.NewIntVar(lo, hi, ""); md.Add(y == e)
            else:
                dummy[0] += 1; d0 = dummy[0]; y = md.NewIntVar(lo, d0, "")
                md.Add(y == e).OnlyEnforceIf(pres); md.Add(y <= hi).OnlyEnforceIf(pres)
                md.Add(y == d0).OnlyEnforceIf(pres.Not())
            ys.append(y)
        md.AddAllDifferent(ys)
    def cond(pres, c):
        if pres is None: md.Add(c)
        else: md.Add(c).OnlyEnforceIf(pres)
    sig = nsame
    for s in svals:
        J = B * s + r
        stems = []
        for b in range(B + S):
            for j in (range(s + 2) if b < B else [0]):
                ex = {k: T[b, k][0] + s * T[b, k][1] + (j * T[b, k][2] if b < B else 0) for k in K}
                pres = None
                if b < B and j >= s - 1:
                    pres = md.NewBoolVar("")
                    md.Add(eps[b] >= j - s + 1).OnlyEnforceIf(pres); md.Add(eps[b] <= j - s).OnlyEnforceIf(pres.Not())
                stems.append((pres, ex))
        top, bot, small, co, dl, sl = [], [], [], [], [], []
        for p, e in stems:
            c = [0] + [e["c%d" % k] for k in range(1, A + 1)]
            for k in range(1, A + 1):
                (top if k % 2 else bot).append((p, c[k])); co.append((p, c[k - 1] + c[k]))
                if k >= 2: cond(p, c[k] > c[k - 2])
            h = c[A]
            for t in range(q):
                x = e["f%d" % t]
                if t < nsame:
                    (top if hub_top else bot).append((p, x))
                    L = md.NewIntVar(-8 * J, 8 * J, ""); md.Add(L == h - x)
                    Ab = md.NewIntVar(0, 8 * J, ""); md.AddAbsEquality(Ab, L); small.append((p, Ab))
                else:
                    (bot if hub_top else top).append((p, x)); co.append((p, h + x)); cond(p, x > c[A - 1])
            dl.append((p, e["d"])); sl.append((p, h + e["d"]))
        perm(top, 0, tau * J - 1); perm(bot, 1, beta * J); perm(co, 0, (A + q - sig) * J - 1)
        if sig: perm(small, 1, sig * J)
        perm(dl, sig * J + 1, sig * J + J)
        lo = tau * J if hub_top else beta * J + 1
        perm(sl, lo, lo + J - 1)
    if extra: extra(md, T, eps)
    return md, T, eps, K

def solve(A, q, tau, nsame, B, r, S, svals, secs=120, workers=4, seed=0, **kw):
    md, T, eps, K = build(A, q, tau, nsame, B, r, S, svals, **kw)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    sv.parameters.random_seed = seed
    st = sv.Solve(md)
    if st == cp_model.INFEASIBLE: return "infeasible"
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    tm = dict(A=A, q=q, tau=tau, nsame=nsame, B=B, r=r, S=S, eps=[sv.Value(e) for e in eps], blocks=[])
    for b in range(B + S):
        tm["blocks"].append({k: [sv.Value(T[b, k][0]), sv.Value(T[b, k][1])] + ([sv.Value(T[b, k][2])] if b < B else []) for k in K})
    return tm

def instantiate(tm, s):
    A, q, B, r, S = tm["A"], tm["q"], tm["B"], tm["r"], tm["S"]; J = B * s + r
    core = []
    for b, blk in enumerate(tm["blocks"]):
        for j in range(s + tm["eps"][b] if b < B else 1):
            v = {k: blk[k][0] + blk[k][1] * s + (blk[k][2] * j if b < B else 0) for k in blk}
            core.append(([v["c%d" % k] for k in range(1, A + 1)],
                         [(t < tm["nsame"], v["f%d" % t]) for t in range(q)], v["d"]))
    return dict(J=J, A=A, q=q, tau=tm["tau"], beta=A + q - tm["tau"], core=core)

if __name__ == "__main__":
    from verify_core import verify
    A, q, tau, nsame, B, r, S = map(int, sys.argv[1:8]); svals = [int(x) for x in sys.argv[8].split(",")]
    secs = float(sys.argv[9]) if len(sys.argv) > 9 else 120
    c1 = int(sys.argv[10]) if len(sys.argv) > 10 else 12
    c0 = int(sys.argv[11]) if len(sys.argv) > 11 else 12
    tm = solve(A, q, tau, nsame, B, r, S, svals, secs, c1max=c1, c0max=c0)
    if not isinstance(tm, dict): print(sys.argv[1:9], tm); sys.exit()
    print(json.dumps(tm))
    res = [(s, verify(instantiate(tm, s))) for s in range(1, 61)]
    print("valid s:", [s for s, v in res if v == "ok"])
