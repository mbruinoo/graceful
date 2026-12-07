#!/usr/bin/env python3
"""Ansatz search: zigzag length-3 top block made of NP translation pieces plus G free gadget legs.
Piece j, i = 1..l_j:  b = B_j + i,  p = E_j + sp_j*i,  q = F_j + sq_j*i,  sp_j, sq_j in {+1, -2}
(so c = b+p and a = b+q have slopes 2 or -1).  Gadget legs are unrestricted zigzag legs.
Usage: ansatz.py m k NP G [time] [seed]"""
import sys
GENERAL = '--general' in sys.argv
if GENERAL: sys.argv.remove('--general')
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
sys.path.insert(0, ".")
from zz import is_block


def build(m, k, NP, G, minlen=1, lens=None):
    lo, hi = m + 1, m + 3 * k
    M = cp_model.CpModel()
    big = 10 * hi
    pieces = []
    allb, allc, alla, allp, allq = [], [], [], [], []
    for j in range(NP):
        l = M.NewIntVar(minlen, k, f"l{j}")
        if lens: M.Add(l == lens[j])
        B = M.NewIntVar(lo - 1, hi, f"B{j}"); E = M.NewIntVar(-3 * hi, 3 * hi, f"E{j}"); F = M.NewIntVar(-3 * hi, 3 * hi, f"F{j}")
        up_p = M.NewBoolVar(f"upp{j}"); up_q = M.NewBoolVar(f"upq{j}")
        slots = []
        for i in range(1, k + 1):
            act = M.NewBoolVar("")
            M.Add(l >= i).OnlyEnforceIf(act); M.Add(l < i).OnlyEnforceIf(act.Not())
            b = M.NewIntVar(lo, big + 10 * k * NP + 10, ""); p = M.NewIntVar(-big, big * 3, ""); q = M.NewIntVar(-big, big * 3, "")
            c = M.NewIntVar(-big, big * 3, ""); a = M.NewIntVar(-big, big * 3, "")
            M.Add(b == B + i).OnlyEnforceIf(act)
            M.Add(p == E + i).OnlyEnforceIf([act, up_p]); M.Add(p == E - 2 * i).OnlyEnforceIf([act, up_p.Not()])
            M.Add(q == F + i).OnlyEnforceIf([act, up_q]); M.Add(q == F - 2 * i).OnlyEnforceIf([act, up_q.Not()])
            M.Add(c == b + p).OnlyEnforceIf(act); M.Add(a == b + q).OnlyEnforceIf(act)
            for v in (b, c, a, p, q):
                M.Add(v >= lo).OnlyEnforceIf(act); M.Add(v <= hi).OnlyEnforceIf(act)
            M.Add(p < q).OnlyEnforceIf(act)
            # inactive: distinct dummies
            tag = big + 10 * (j * k + i)
            for t, v in enumerate((b, c, a, p, q)):
                M.Add(v == tag + t).OnlyEnforceIf(act.Not())
            allb.append(b); allc.append(c); alla.append(a); allp.append(p); allq.append(q)
            slots.append((act, b, c, a, p, q))
        pieces.append((l, B, E, F, up_p, up_q, slots))
    gad = []
    for g in range(G):
        b = M.NewIntVar(lo, hi, ""); p = M.NewIntVar(lo, hi, ""); q = M.NewIntVar(lo, hi, "")
        c = M.NewIntVar(lo, hi, ""); a = M.NewIntVar(lo, hi, "")
        if GENERAL:
            u2 = M.NewBoolVar(""); u3 = M.NewBoolVar("")
            M.Add(a == b + q).OnlyEnforceIf(u2); M.Add(a == b - q).OnlyEnforceIf(u2.Not())
            M.Add(c == b + p).OnlyEnforceIf(u3); M.Add(c == b - p).OnlyEnforceIf(u3.Not())
            M.Add(q < a)
        else:
            M.Add(c == b + p); M.Add(a == b + q)
        M.Add(p < q)
        allb.append(b); allc.append(c); alla.append(a); allp.append(p); allq.append(q)
        gad.append((b, c, a, p, q))
    M.Add(sum(pc[0] for pc in pieces) + G == k)
    # dummies of inactive slots: labels dummies use offsets 0,1,2 ; lengths dummies 2(a),3,4 -> a shared, ok
    M.AddAllDifferent(allb + allc + alla)
    M.AddAllDifferent(alla + allp + allq)
    for j in range(NP - 1):
        M.Add(pieces[j][1] < pieces[j + 1][1])
    return M, pieces, gad


def run(m, k, NP, G, tl=60, seed=0, workers=4, minlen=1, lens=None):
    M, pieces, gad = build(m, k, NP, G, minlen, lens)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl
    S.parameters.num_workers = workers; S.parameters.random_seed = seed
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return S.StatusName(r), None, None
    legs = []; desc = []
    for (l, B, E, F, upp, upq, slots) in pieces:
        L = S.Value(l)
        desc.append((L, S.Value(B), S.Value(E), "+1" if S.Value(upp) else "-2", S.Value(F), "+1" if S.Value(upq) else "-2"))
        for (act, b, c, a, p, q) in slots[:L]:
            legs.append((S.Value(a), S.Value(b), S.Value(c)))
    for (b, c, a, p, q) in gad: legs.append((S.Value(a), S.Value(b), S.Value(c)))
    assert is_block(m, k, legs), legs
    return "SAT", desc, legs


if __name__ == "__main__":
    m, k, NP, G = map(int, sys.argv[1:5])
    tl = float(sys.argv[5]) if len(sys.argv) > 5 else 60
    seed = int(sys.argv[6]) if len(sys.argv) > 6 else 0
    minlen = int(sys.argv[7]) if len(sys.argv) > 7 else 1
    lens = [int(t) for t in sys.argv[8].split(",")] if len(sys.argv) > 8 else None
    st, desc, legs = run(m, k, NP, G, tl, seed, minlen=minlen, lens=lens)
    print(m, k, NP, G, st)
    if desc:
        for d in desc: print("piece l=%d B=%d p=E%s*i E=%d  q=F%s*i F=%d" % (d[0], d[1], d[3], d[2], d[5], d[4]))
        for a, b, c in legs[sum(d[0] for d in desc):]: print("gadget", (a, b, c), "p", c - b, "q", a - b)
