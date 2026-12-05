# Template search: find a pairing made of B "reversal blocks" whose start points and sizes are affine in r,
# valid simultaneously for several r.  Block: hubs h0, h0+1, .., h0+n-1 paired with partners p0, p0-1, ..,
# p0-n+1 (partner decreases as hub increases), so the lengths |p-h| move in steps of 2.
#   h0 = A1*r + B1,  p0 = A2*r + B2,  n = A3*r + B3  (A*, B* small integers, the same for every r).
# Modes:
#   leaf: partners are leaves (set O), lengths |p-h| = 1..J once, either side of the hub;
#   slot: partners are slots (set E), partner above hub, d = p-h in D once.
# Hub set H and the sets O, E, D are functions of (J, k, r).  J = 4r+2 (even case) or J = 4r+3 (odd case).
import sys
from ortools.sat.python import cp_model

def build(mode, Rs, B, Jf, Hf, Pf, Lf, Amax=8, Bmax=8, A3max=2, fixblocks=()):
    md = cp_model.CpModel()
    blocks = []
    for b in range(B):
        v = dict(A1=md.NewIntVar(0, Amax, ""), B1=md.NewIntVar(-Bmax, Bmax, ""),
                 A2=md.NewIntVar(0, Amax, ""), B2=md.NewIntVar(-Bmax, Bmax, ""),
                 A3=md.NewIntVar(0, A3max, ""), B3=md.NewIntVar(-Bmax, Bmax, ""),
                 below=md.NewBoolVar(""))
        blocks.append(v)
    for b, vals in fixblocks:
        for key, val in vals.items(): md.Add(blocks[b][key] == val)
    for r in Rs:
        J = Jf(r); H = set(Hf(J, r)); P = set(Pf(J, r)); Ls = sorted(Lf(J, r))
        top = max(max(H), max(P)) + 2
        hub_iv, par_iv = [], []; tracks = {0: [], 1: []}; tot = []
        # track = parity of length; position in track: index of length within the sorted lengths of that parity
        odd = [l for l in Ls if l % 2]; even = [l for l in Ls if l % 2 == 0]
        # lengths must form a set that is a union of 'step-2' runs -> represent by index into odd/even lists;
        # we require lengths lists of each parity to be contiguous step-2 sequences (true for our D and 1..J
        # up to a top exception) -> handle general case via allowed-assignment of min length.
        for v in blocks:
            h0 = md.NewIntVar(1, top, ""); p0 = md.NewIntVar(1, top, ""); n = md.NewIntVar(1, J, "")
            md.Add(h0 == v["A1"]*r + v["B1"]); md.Add(p0 == v["A2"]*r + v["B2"]); md.Add(n == v["A3"]*r + v["B3"])
            md.Add(h0 + n <= top); md.Add(p0 + 1 <= top)
            hub_iv.append(md.NewIntervalVar(h0, n, md.NewIntVar(1, top+J, ""), ""))
            ps = md.NewIntVar(1, top, ""); md.Add(ps == p0 - n + 1)
            par_iv.append(md.NewIntervalVar(ps, n, md.NewIntVar(1, top+J, ""), ""))
            tot.append(n)
            # lengths: below: p < h, length q = h0-p0 (first, smallest), step +2;  above: length p0-h0 first (largest)
            lmin = md.NewIntVar(1, 2*J+2, "")
            if mode == "slot": md.Add(v["below"] == 0)
            md.Add(lmin == h0 - p0).OnlyEnforceIf(v["below"])
            md.Add(lmin == p0 - h0 - 2*(n-1)).OnlyEnforceIf(v["below"].Not())
            # parity and index within track
            par = md.NewBoolVar("")  # 1 = odd
            t = md.NewIntVar(0, J, "")
            # map lmin to (parity, index) via element tables over the allowed lengths list
            Lall = odd + even
            idx = md.NewIntVar(0, len(Lall)-1, "")
            md.AddElement(idx, Lall, lmin)
            md.Add(idx < len(odd)).OnlyEnforceIf(par); md.Add(idx >= len(odd)).OnlyEnforceIf(par.Not())
            md.Add(t == idx).OnlyEnforceIf(par); md.Add(t == idx - len(odd)).OnlyEnforceIf(par.Not())
            # within a track consecutive indices must be step-2 apart: enforce lmax in list at index t+n-1
            lmax = md.NewIntVar(1, 2*J+2, ""); md.Add(lmax == lmin + 2*(n-1))
            idx2 = md.NewIntVar(0, len(Lall)-1, ""); md.AddElement(idx2, Lall, lmax)
            md.Add(idx2 == idx + n - 1)
            for pv, lst in ((1, odd), (0, even)):
                lit = par if pv else par.Not()
                end = md.NewIntVar(0, 2*J, "")
                iv = md.NewOptionalIntervalVar(t, n, end, lit, "")
                md.Add(end <= len(lst)).OnlyEnforceIf(lit)
                z = md.NewIntVar(0, J, ""); md.Add(z == n).OnlyEnforceIf(lit); md.Add(z == 0).OnlyEnforceIf(lit.Not())
                tracks[pv].append((iv, z))
        # partitions
        nonH = [c for c in range(1, top) if c not in H]; nonP = [c for c in range(1, top) if c not in P]
        for c in nonH: hub_iv.append(md.NewIntervalVar(c, 1, c+1, ""))
        for c in nonP: par_iv.append(md.NewIntervalVar(c, 1, c+1, ""))
        md.AddNoOverlap(hub_iv); md.AddNoOverlap(par_iv)
        md.Add(sum(tot) == len(H)); assert len(H) == len(Ls)
        for pv, lst in ((1, odd), (0, even)):
            md.AddNoOverlap([iv for iv, z in tracks[pv]]); md.Add(sum(z for iv, z in tracks[pv]) == len(lst))
    # symmetry breaking: order blocks by B1 at first r
    return md, blocks

def solve(mode, Rs, B, Jf, Hf, Pf, Lf, secs, **kw):
    md, blocks = build(mode, Rs, B, Jf, Hf, Pf, Lf, **kw)
    r0 = Rs[0]
    hs = [md.NewIntVar(-100, 1000, "") for _ in blocks]
    for h, v in zip(hs, blocks): md.Add(h == v["A1"]*r0 + v["B1"])
    for a, b in zip(hs, hs[1:]): md.Add(a < b)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    st = s.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return {cp_model.INFEASIBLE: "none"}.get(st, "unknown")
    return [{k: s.Value(x) for k, x in v.items()} for v in blocks]

def show(res):
    if isinstance(res, str): return res
    out = []
    for v in res:
        out.append("h0=%d r%+d  p0=%d r%+d  n=%d r%+d  %s" % (v["A1"], v["B1"], v["A2"], v["B2"], v["A3"], v["B3"], "below" if v["below"] else "above"))
    return "\n".join(out)

def expand(res, r):
    pairs = []
    for v in res:
        h0 = v["A1"]*r + v["B1"]; p0 = v["A2"]*r + v["B2"]; n = v["A3"]*r + v["B3"]
        pairs += [(h0+i, p0-i) for i in range(n)]
    return pairs
