# Claim 2: a6/REPORT.md sections 1 and 3.
import sys, os, random, itertools
sys.path.insert(0, os.path.dirname(__file__))
from ortools.sat.python import cp_model
import ublock, sat, core as C
out = lambda *a: print(*a, flush=True)
TL = float(sys.argv[1]) if len(sys.argv) > 1 else 30
part = sys.argv[2] if len(sys.argv) > 2 else "12345"


def topmatch(J, a, hubs, nt):
    """exists assignment of top cells [aJ, aJ+n-1] (nt per hub) with co-lengths [2aJ, 2aJ+n-1]?"""
    n = nt * J
    m = cp_model.CpModel(); uf = []; co = []
    for c in range(J):
        for i in range(nt):
            u = m.NewIntVar(a * J, a * J + n - 1, ""); uf.append(u)
            v = m.NewIntVar(2 * a * J, 2 * a * J + n - 1, ""); m.Add(v == u + hubs[c]); co.append(v)
    m.AddAllDifferent(uf); m.AddAllDifferent(co)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = 30
    return S.Solve(m) in (cp_model.OPTIMAL, cp_model.FEASIBLE)


if "1" in part:
    out("== section 1: does 'partition + pairing' (as written) imply a core when there are top leaves?")
    for (a, q, nt) in [(3, 2, 1), (3, 3, 1), (2, 2, 1), (2, 3, 1)]:
        for J in range(3, 7):
            m, V = ublock.build(J, a, q, nt, toponly=False)
            class CB(cp_model.CpSolverSolutionCallback):
                def __init__(s): super().__init__(); s.n = 0; s.bad = 0; s.ex = None
                def on_solution_callback(s):
                    s.n += 1
                    hubs = [s.Value(x) for x in V["hubs"]]
                    if not topmatch(J, a, hubs, nt):
                        s.bad += 1
                        if s.ex is None: s.ex = ([[s.Value(x) for x in p] for p in V["P"]], [[s.Value(x) for x in L] for L in V["leaves"]])
                    if s.n >= 300: s.StopSearch()
            S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = TL
            S.parameters.enumerate_all_solutions = True; S.parameters.num_workers = 1
            cb = CB(); st = S.Solve(m, cb)
            out(f"A={2*a} q={q} nt={nt} J={J}: status {S.StatusName(st)}; partition+pairing solutions seen {cb.n};"
                f" without a top-leaf placement: {cb.bad}; example {cb.ex}")

if "2" in part:
    out("== validate own u-block model (with the top-leaf condition) against the hypothesis/tree checker")
    for (a, q, nt) in [(2, 2, 0), (2, 2, 1), (3, 2, 0), (3, 2, 1), (3, 3, 0), (3, 3, 1), (2, 3, 1)]:
        for J in range(3, 9):
            m, V = ublock.build(J, a, q, nt)
            name, sol = ublock.solve(m, V, tl=TL)
            if sol:
                core = ublock.to_core(J, a, q, nt, sol)
                h = C.hyp(J, 2 * a, q, core); U, Dn = C.updown(core)
                ok = all(h[k] for k in "TBSKOP") and all(C.tree_ok(J, 2 * a, q, core, M) for M in (q, q + 1, q + 2))
                extra = ""
                if a == 3 and q == 2 and nt == 1: extra = f"U={U} pred (5J-J^2)/4={(5*J-J*J)/4}"
                out(f"A={2*a} q={q} nt={nt} J={J}: {name} core ok={ok} U={U} Dn={Dn} {extra}")
            else:
                out(f"A={2*a} q={q} nt={nt} J={J}: {name}")

if "3" in part:
    out("== section 3 parity identity, random test (general form: 2a = (J+1)/2 + 2e1 - 2e2 + 6e3 - 2J + Lodd)")
    rnd = random.Random(1)
    tested = 0
    for J in (3, 5, 7, 9, 11, 13):
        for trial in range(20000):
            r, w, z = [rnd.sample(range(J), J) for _ in range(3)]
            B2 = [J + r[c] - c for c in range(J)]; B4 = [2 * J + w[c] - c for c in range(J)]; B6 = [3 * J + z[c] - c for c in range(J)]
            allb = B2 + B4 + B6
            if len(set(allb)) != 3 * J: continue
            rest = [x for x in range(1, 5 * J + 1) if x not in set(allb)]
            if len(rest) != 2 * J: continue
            rnd.shuffle(rest)
            a_ = 0; Lodd = 0
            for c in range(J):
                for f in rest[2 * c: 2 * c + 2]:
                    if (f - B6[c]) % 2: Lodd += 1
                    if f % 2 == 1 and B6[c] % 2 == 0: a_ += 1
            e = [sum(1 for c in range(J) if c % 2 == 0 and p[c] % 2 == 1) for p in (r, w, z)]
            lhs = 2 * a_; rhs = (J + 1) // 2 + 2 * e[0] - 2 * e[1] + 6 * e[2] - 2 * J + Lodd
            tested += 1
            if lhs != rhs: out("MISMATCH", J, r, w, z, rest); break
    out("random instances tested:", tested)
    # reversal: e_i = 0, so 2a = (1-J)/2 < 0 when Lodd = J
    for J in (5, 7, 9):
        rev = [J - 1 - c for c in range(J)]
        out("J", J, "reversal e =", [sum(1 for c in range(J) if c % 2 == 0 and p[c] % 2 == 1) for p in (rev,)])

if "4" in part:
    out("== section 3 upward budget on actual A=4, q=2, one-sided u-block cores (a=2)")
    E = os.path.join(os.path.dirname(__file__), "..", "explore")
    cores = C.load(os.path.join(E, "a4even/certs_A4even.jsonl"))
    for J in range(3, 12):  # add own u-block cores, both parities
        m, V = ublock.build(J, 2, 2, 0); name, sol = ublock.solve(m, V, tl=TL)
        if sol: cores.append((J, 4, 2, ublock.to_core(J, 2, 2, 0, sol)))
    for J, A, q, core in cores:
        a = A // 2
        ub = all(p[0] == c for c, (p, _, _) in enumerate(sorted(core, key=lambda t: t[0][0]))) and \
             all(p[2] == J + p[0] for p, _, _ in core)
        hubs = [p[-1] for p, _, _ in core]
        top_cells = set(range((a + 1) * J, (a + 2) * J + 1))
        up_top = sum(f - p[-1] for p, L, _ in core for same, f in L if same and f in top_cells)
        allup = all(f > p[-1] for p, L, _ in core for same, f in L if same and f in top_cells)
        U, Dn = C.updown(core)
        out(f"J={J} u-block={ub} hubs<= (a+1)J-1: {max(hubs) <= (a+1)*J-1}  leaves in [(a+1)J,(a+2)J] all upward: {allup}"
            f"  their up-length {up_top} >= J^2+3J/2={J*J+1.5*J}: {up_top >= J*J+1.5*J}  U={U} == 2J^2+J-aJ(J-1)/4={2*J*J+J-a*J*(J-1)/4}: {U == 2*J*J+J-a*J*(J-1)/4}")

if "5" in part:
    out("== section 3 first bullet: one-sided q=1, A=6 (generic model, (P) on)")
    for J in range(2, 10):
        m, st, d, _ = sat.build(J, 6, 1, J, fixed_sides="same")
        name, core = sat.solve(m, st, d, tl=TL)
        out("J", J, name, "bound A(J-1) <= 4q(qJ+1):", 6 * (J - 1) <= 4 * (J + 1), "Cor22.10 J=0,1 mod 4:", J % 4 in (0, 1),
            "" if core is None else ("core ok", all(C.hyp(J, 6, 1, core)[k] for k in "TBSKOP")))
