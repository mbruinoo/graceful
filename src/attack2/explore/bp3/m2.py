# m2.py: full BP_J model in displacement form (O(J^2) minimum encoding), with an optional
# "affine-periodic" structure: the domain is cut at the anchors 0, k, 2k, 3k, 4k (k = floor((J-1)/2));
# away from the anchors (distance > rad) each residue class mod q in each segment follows
# t(x+q) = t(x) + r for one r chosen (by the solver) from R.
import sys, time, json
from ortools.sat.python import cp_model
from bp import shifts, Sset, check_bp


def build(J, q=4, R=(-2, 2), rad=None, fixr=None, wrule=None, extra=None):
    T, mult = shifts(J); k = (J - 1) // 2
    M = set(range(0, 2 * J + 1)) - {1}
    N = 2 * J
    md = cp_model.CpModel(); z = {}
    for x in range(1, N + 1):
        for t in T:
            if x + t in M: z[x, t] = md.NewBoolVar("")
        md.AddExactlyOne([z[x, t] for t in T if (x, t) in z])
    for v in M: md.AddExactlyOne([z[v - t, t] for t in T if (v - t, t) in z])
    for t in T: md.Add(sum(z[x, t] for x in range(1, N + 1) if (x, t) in z) == mult[t])
    pre = {}; mn = {}
    for t in T:
        prev = None
        for x in range(1, N + 1):
            p = md.NewBoolVar("")
            zz = z.get((x, t))
            if prev is None:
                if zz is None: md.Add(p == 0)
                else: md.Add(p == zz)
            else:
                md.AddImplication(prev, p)
                if zz is not None:
                    md.AddImplication(zz, p)
                    md.AddBoolOr([p.Not(), prev, zz])
                    m = md.NewBoolVar(""); mn[x, t] = m
                    md.AddImplication(m, zz); md.AddImplication(m, prev.Not())
                    md.AddBoolOr([m, zz.Not(), prev])
                else:
                    md.Add(p == prev)
            if prev is None and zz is not None: mn[x, t] = zz
            pre[x, t] = p; prev = p
    S = Sset(J); y = {}
    for x in range(1, N + 1):
        for w in range(J):
            if x - w in S: y[x, w] = md.NewBoolVar("")
        md.Add(sum(y[x, w] for w in range(J) if (x, w) in y) == sum(mn[x, t] for t in T if (x, t) in mn))
    for w in range(J): md.AddExactlyOne([v for (x, ww), v in y.items() if ww == w])
    for s in S: md.AddExactlyOne([v for (x, w), v in y.items() if x - w == s])
    sel = {}
    if rad is not None:
        anchors = [0, k, 2 * k, 3 * k, N]
        for sg in range(4):
            lo, hi = anchors[sg] + rad, anchors[sg + 1] - rad
            for rho in range(q):
                opts = [fixr[sg][rho]] if fixr else list(R)
                ch = {r: md.NewBoolVar("") for r in opts}
                md.AddExactlyOne(ch.values()); sel[sg, rho] = ch
                for x in range(lo, hi - q + 1):
                    if x % q != rho: continue
                    for t in T:
                        if (x, t) not in z: continue
                        for r, c in ch.items():
                            if (x + q, t + r) in z:
                                md.AddBoolOr([z[x, t].Not(), c.Not(), z[x + q, t + r]])
                            else:
                                md.AddBoolOr([z[x, t].Not(), c.Not()])
    if extra: extra(md, z, mn, y, J)
    return md, z, mn, y, sel


def run(J, secs=120, workers=4, **kw):
    md, z, mn, y, sel = build(J, **kw)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs
    sv.parameters.num_workers = workers
    t0 = time.time(); st = sv.Solve(md); dt = time.time() - t0
    if st == cp_model.INFEASIBLE: return "INF", dt, None
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return "TO", dt, None
    sh = {x: t for (x, t), v in z.items() if sv.Value(v)}
    wm = {x: w for (x, w), v in y.items() if sv.Value(v)}
    part = {}
    for x in range(1, 2 * J + 1): part.setdefault(sh[x], []).append(x)
    wt = {t: wm[p[0]] for t, p in part.items()}
    assert check_bp(J, part, wt) is True
    rs = {key: [r for r, c in ch.items() if sv.Value(c)][0] for key, ch in sel.items()}
    return (sh, wm, rs), dt, None


if __name__ == "__main__":
    q = int(sys.argv[2]); rad = int(sys.argv[3]); secs = float(sys.argv[4])
    R = tuple(int(a) for a in sys.argv[5].split(",")) if len(sys.argv) > 5 else (-2, 2)
    for J in [int(a) for a in sys.argv[1].split(",")]:
        r, dt, _ = run(J, secs, q=q, R=R, rad=rad)
        if isinstance(r, str): print(J, q, rad, r, round(dt, 1), flush=True); continue
        sh, wm, rs = r
        print(J, q, rad, "SAT", round(dt, 1), sorted(rs.items()), flush=True)
        json.dump(dict(J=J, sh=sh, wm=wm, rs=[[list(a), b] for a, b in rs.items()]), open(f"m2_{J}_{q}_{rad}.json", "w"))
