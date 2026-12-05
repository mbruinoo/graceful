# tmpl3.py -- "template" search for A = 3 core data valid for a whole residue class of J at once.
# J = B*s + r.  The stems are split into B blocks of size s + eps_b (eps_b in {-1,0,1}) and S singletons.
# In block b, stem j (j = 0..size-1) has every coordinate  X = c0 + c1*s + c2*j  with template integers;
# a singleton has X = c0 + c1*s.  The template is solved simultaneously for several values of s, so the same
# integers must work for every one of them; afterwards it is tested for many more s.
# Core conditions (uniform form, q = 2, tau = 3, beta = 2; see REPORT.md):
#   top {u1, uh, uf} = [0,3J-1]; bottom {b2, bf} = [1,2J]; small |uh-uf| = [1,J]; slot uh+d = [3J,4J-1] with
#   d = [J+1,2J]; co {u1, u1+b2, uh+b2, uh+bf} = [0,4J-1]; uh > u1; bf > b2.
#   python3 tmpl3.py B r S s1,s2,... [secs] [c1max] [c0max]
import sys, json
from ortools.sat.python import cp_model
KEYS = ("u1", "b2", "uh", "uf", "bf", "d")

def build(B, r, S, svals, c1max=12, c0max=12, c2max=2, extra=None):
    md = cp_model.CpModel()
    T = {}
    for b in range(B + S):
        for k in KEYS:
            T[b, k] = (md.NewIntVar(-c0max, c0max, ""), md.NewIntVar(-c1max, c1max, ""),
                       md.NewIntVar(-c2max, c2max, "") if b < B else None)
    eps = [md.NewIntVar(-1, 1, "") for b in range(B)]
    md.Add(sum(eps) + S == r)
    dummy = [10 ** 6]
    def dm():
        dummy[0] += 1; return dummy[0]
    for s in svals:
        J = B * s + r
        stems = []   # (pres or None, {k: expr})
        for b in range(B + S):
            js = range(s + 2) if b < B else [0]
            for j in js:
                ex = {k: T[b, k][0] + s * T[b, k][1] + (j * T[b, k][2] if b < B else 0) for k in KEYS}
                if b < B and j >= s - 1:
                    pres = md.NewBoolVar("")
                    md.Add(eps[b] >= j - s + 1).OnlyEnforceIf(pres)
                    md.Add(eps[b] <= j - s).OnlyEnforceIf(pres.Not())
                else: pres = None
                stems.append((pres, ex))
        def perm(exprs_with_pres, lo, hi):
            ys = []
            for pres, e in exprs_with_pres:
                if pres is None:
                    y = md.NewIntVar(lo, hi, ""); md.Add(y == e)
                else:
                    d0 = dm(); y = md.NewIntVar(lo, d0, "")
                    md.Add(y == e).OnlyEnforceIf(pres); md.Add(y <= hi).OnlyEnforceIf(pres)
                    md.Add(y == d0).OnlyEnforceIf(pres.Not())
                ys.append(y)
            md.AddAllDifferent(ys)
        perm([(p, e[k]) for p, e in stems for k in ("u1", "uh", "uf")], 0, 3 * J - 1)
        perm([(p, e[k]) for p, e in stems for k in ("b2", "bf")], 1, 2 * J)
        perm([(p, e["d"]) for p, e in stems], J + 1, 2 * J)
        perm([(p, e["uh"] + e["d"]) for p, e in stems], 3 * J, 4 * J - 1)
        perm([(p, x) for p, e in stems for x in (e["u1"], e["u1"] + e["b2"], e["uh"] + e["b2"], e["uh"] + e["bf"])], 0, 4 * J - 1)
        sm = []
        for p, e in stems:
            L = md.NewIntVar(-4 * J, 4 * J, ""); md.Add(L == e["uh"] - e["uf"])
            A = md.NewIntVar(0, 4 * J, ""); md.AddAbsEquality(A, L)
            sm.append((p, A))
            for c in (e["uh"] > e["u1"], e["bf"] > e["b2"]):
                if p is None: md.Add(c)
                else: md.Add(c).OnlyEnforceIf(p)
        perm(sm, 1, J)
    if extra: extra(md, T, eps)
    return md, T, eps

def solve(B, r, S, svals, secs=120, workers=4, **kw):
    md, T, eps = build(B, r, S, svals, **kw)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = workers
    st = sv.Solve(md)
    if st == cp_model.INFEASIBLE: return "infeasible"
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    tm = {"B": B, "r": r, "S": S, "eps": [sv.Value(e) for e in eps], "blocks": []}
    for b in range(B + S):
        tm["blocks"].append({k: [sv.Value(T[b, k][0]), sv.Value(T[b, k][1])] + ([sv.Value(T[b, k][2])] if b < B else []) for k in KEYS})
    return tm

def instantiate(tm, s):
    B, r, S = tm["B"], tm["r"], tm["S"]; J = B * s + r
    core = []
    for b, blk in enumerate(tm["blocks"]):
        size = s + tm["eps"][b] if b < B else 1
        for j in range(size):
            v = {k: blk[k][0] + blk[k][1] * s + (blk[k][2] * j if b < B else 0) for k in KEYS}
            core.append(([v["u1"], v["b2"], v["uh"]], [(True, v["uf"]), (False, v["bf"])], v["d"] - J))
    return J, core

def core_dict(J, core):
    # coresat's realise() takes d as the progression offset itself
    return dict(J=J, A=3, q=2, tau=3, beta=2, sig=1, kap=4, core=[(p, l, d + J) for p, l, d in core])

if __name__ == "__main__":
    from coresat import realise
    from check3 import check
    B, r, S = map(int, sys.argv[1:4]); svals = [int(x) for x in sys.argv[4].split(",")]
    secs = float(sys.argv[5]) if len(sys.argv) > 5 else 120
    c1max = int(sys.argv[6]) if len(sys.argv) > 6 else 12
    c0max = int(sys.argv[7]) if len(sys.argv) > 7 else 12
    tm = solve(B, r, S, svals, secs, c1max=c1max, c0max=c0max)
    if not isinstance(tm, dict): print(B, r, S, svals, tm); sys.exit()
    print(json.dumps(tm))
    good = []
    for s in range(1, 41):
        J, core = instantiate(tm, s)
        if J < 3: continue
        ok = all(check(J, 3, M, realise(core_dict(J, core), M)) == "ok" for M in (2, 3, 5))
        good.append((s, ok))
    print("valid s:", [s for s, ok in good if ok]); print("fails s:", [s for s, ok in good if not ok])
