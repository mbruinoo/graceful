"""Search A=3, q=1 cores with s same-side (top) leaves and J-s opposite
(bottom) leaves, i.e. tau*J = 2J+s (Prop. 2 covers only s = J).
Model written from the Lemma text; every solution is re-checked with
lemma.hypotheses and lemma.direct_check for M = 1..20.
Usage: python3 -B a3q1_mixed.py Jlo Jhi seconds [out.jsonl]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ortools.sat.python import cp_model
from fractions import Fraction
from lemma import hypotheses, construct, direct_check

def solve(J, s, secs):
    md = cp_model.CpModel()
    tJ, bJ, kJ = 2 * J + s, 2 * J - s, 4 * J - s
    u1 = [md.NewIntVar(0, tJ - 1, "") for _ in range(J)]
    uh = [md.NewIntVar(0, tJ - 1, "") for _ in range(J)]
    b2 = [md.NewIntVar(1, bJ, "") for _ in range(J)]
    uf = [md.NewIntVar(0, tJ - 1, "") for _ in range(s)]
    bf = [md.NewIntVar(1, bJ, "") for _ in range(J - s)]
    de = [md.NewIntVar(s + 1, s + J, "") for _ in range(J)]
    md.AddAllDifferent(u1 + uh + uf)
    md.AddAllDifferent(b2 + bf)
    L = []
    for i in range(s):
        l = md.NewIntVar(1, s, ""); md.AddAbsEquality(l, uh[i] - uf[i]); L.append(l)
    if L: md.AddAllDifferent(L)
    C = []
    for i in range(J):
        C += [u1[i], u1[i] + b2[i], b2[i] + uh[i]]
        md.Add(uh[i] > u1[i])
    for j in range(J - s):
        i = s + j
        C.append(uh[i] + bf[j]); md.Add(bf[j] > b2[i])
    Cv = []
    for e in C:
        v = md.NewIntVar(0, kJ - 1, ""); md.Add(v == e); Cv.append(v)
    md.AddAllDifferent(Cv)
    md.AddAllDifferent(de)
    sl = []
    for i in range(J):
        v = md.NewIntVar(tJ, tJ + J - 1, ""); md.Add(v == uh[i] + de[i]); sl.append(v)
    md.AddAllDifferent(sl)
    md.Add(u1[0] < u1[s - 1]) if s >= 2 else None
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs
    sv.parameters.num_workers = 4
    st = sv.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return sv.StatusName(st), None
    g = sv.Value
    core = []
    for i in range(J):
        leaf = [(True, g(uf[i]))] if i < s else [(False, g(bf[i - s]))]
        core.append(([g(u1[i]), g(b2[i]), g(uh[i])], leaf, g(de[i])))
    return "FOUND", core

J0, J1, secs = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
for J in range(J0, J1 + 1):
    res = []
    for s in range(0, J + 1):
        st, core = solve(J, s, secs)
        tag = st
        if core:
            tau, beta = Fraction(2 * J + s, J), Fraction(2 * J - s, J)
            f = hypotheses(J, 3, 1, tau, beta, core)
            bad = [M for M in range(1, 21)
                   if direct_check(J, 3, M, *construct(J, 3, 1, tau, beta, core, M)[:2])]
            tag = "FOUND hyp%s direct_fail%s" % (f, bad)
            print("  J=%d s=%d core=%s" % (J, s, core))
            if len(sys.argv) > 4 and not f and not bad:
                with open(sys.argv[4], "a") as fh:
                    fh.write(json.dumps({"J": J, "A": 3, "q": 1, "tauJ": 2*J+s, "betaJ": 2*J-s, "core": core}) + "\n")
        res.append("s=%d:%s" % (s, tag))
    print("J=%d" % J, "; ".join(res), flush=True)
