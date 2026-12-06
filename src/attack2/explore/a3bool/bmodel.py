# bmodel.py -- Boolean (cell-assignment) model for A = 3, q = 2 core data (README Lemma 22.1).
#
# Stem i (0..J-1) has offset delta_i = s+1+i (fixed: removes the stem symmetry).
# One Boolean per (stem, cell) for u1, b2, hub, top leaves, bottom leaves; hub_i = 2J-1-i+r_i with
# r a permutation of [0,J-1] (this is (P)).  Co-lengths and same-side lengths are auxiliary
# Booleans per (stem, value), forced by ternary clauses x_a & y_b -> z_{a+b} and counted exactly.
# Every constraint is a clause or "sum of literals = constant" (exact cover).
#
# Backends: CP-SAT (Boolean only) and pure SAT (pysat CardEnc + kissat/cadical).
#   tops[i]  number of top leaves of stem i (0,1,2), or None (free; s is the total)
#   pin      dict name -> {i: allowed values}, names u1,b2,h,lt,lb
#   setpin   dict name -> allowed value set for all stems
import itertools


class CNF:
    def __init__(self):
        self.n = 0; self.cl = []
    def var(self):
        self.n += 1; return self.n
    def clause(self, l): self.cl.append(list(l))
    def eq(self, lits, k):
        from pysat.card import CardEnc, EncType
        lits = list(lits)
        if k < 0 or k > len(lits): self.cl.append([]); return
        if k == 0:
            for x in lits: self.cl.append([-x])
            return
        if len(lits) == 1:
            self.cl.append([lits[0]]); return
        enc = CardEnc.equals(lits=lits, bound=k, top_id=self.n, encoding=EncType.seqcounter if k > 1 else EncType.ladder)
        self.n = max(self.n, enc.nv); self.cl += enc.clauses
    def le(self, lits, k):
        from pysat.card import CardEnc, EncType
        lits = list(lits)
        if k >= len(lits): return
        enc = CardEnc.atmost(lits=lits, bound=k, top_id=self.n, encoding=EncType.seqcounter)
        self.n = max(self.n, enc.nv); self.cl += enc.clauses


class CPS:
    def __init__(self):
        from ortools.sat.python import cp_model
        self.md = cp_model.CpModel(); self.v = [None]
    def var(self):
        self.v.append(self.md.NewBoolVar("")); return len(self.v) - 1
    def lit(self, x): return self.v[x] if x > 0 else self.v[-x].Not()
    def clause(self, l): self.md.AddBoolOr([self.lit(x) for x in l])
    def eq(self, lits, k):
        lits = list(lits)
        if k == 1: self.md.AddExactlyOne([self.lit(x) for x in lits])
        else: self.md.Add(sum(self.lit(x) for x in lits) == k)
    def le(self, lits, k):
        self.md.Add(sum(self.lit(x) for x in lits) <= k)


def build(E, J, s, tops=None, pin=None, setpin=None):
    T = 2 * J + s; B = 3 * J - s; K = 5 * J - s
    pin = pin or {}; setpin = setpin or {}
    X = {}

    def allowed(name, i, v):
        if name in setpin and v not in setpin[name]: return False
        p = pin.get(name)
        if p is None or i not in p: return True
        return v in p[i]

    def mk(name, i, dom):
        d = {v: E.var() for v in dom if allowed(name, i, v)}
        X[(name, i)] = d
        return d

    topcells = {v: [] for v in range(T)}
    botcells = {v: [] for v in range(1, B + 1)}
    colen = {w: [] for w in range(K)}
    slen = {d: [] for d in range(1, s + 1)}
    for i in range(J):
        hd = [h for h in range(2 * J - 1 - i, 3 * J - 1 - i) if h < T]
        H = mk("h", i, hd)
        hmax = max(H) if H else 0
        U = mk("u1", i, range(0, min(T, K, hmax)))
        B2 = mk("b2", i, range(1, B + 1))
        LT = mk("lt", i, range(T))
        LB = mk("lb", i, range(2, B + 1))
        for d in (U, B2, H): E.eq(d.values(), 1)
        tc = tops[i] if tops is not None else None
        if tc is None:
            E.eq(list(LT.values()) + list(LB.values()), 2)
        else:
            E.eq(LT.values(), tc); E.eq(LB.values(), 2 - tc)
        for v, x in U.items(): topcells[v].append(x); colen[v].append(x)
        for v, x in H.items(): topcells[v].append(x)
        for v, x in LT.items(): topcells[v].append(x)
        for v, x in B2.items(): botcells[v].append(x)
        for v, x in LB.items(): botcells[v].append(x)
        for a, xa in U.items():                      # (O) h > u1
            for h, xh in H.items():
                if h <= a: E.clause([-xa, -xh])
        for b, xb in B2.items():                     # (O) lb > b2
            for v, xv in LB.items():
                if v <= b: E.clause([-xb, -xv])
        C2 = {w: E.var() for w in range(K)}
        C3 = {w: E.var() for w in range(K)}
        C4 = {w: E.var() for w in range(K)}
        for nm, C in (("x2", C2), ("x3", C3), ("x4", C4)):   # co-length pins
            for w, x in C.items():
                if not allowed(nm, i, w): E.clause([-x])
        E.eq(C2.values(), 1); E.eq(C3.values(), 1)
        if tc is None: E.eq(list(C4.values()) + list(LT.values()), 2)
        else: E.eq(C4.values(), 2 - tc)
        for (P, Q, C) in ((U, B2, C2), (B2, H, C3), (H, LB, C4)):
            for (a, xa), (b, xb) in itertools.product(P.items(), Q.items()):
                w = a + b
                E.clause([-xa, -xb, C[w]] if w < K else [-xa, -xb])
        for w in range(K): colen[w] += [C2[w], C3[w], C4[w]]
        D = {d: E.var() for d in range(1, s + 1)}
        if tc is None: E.eq(list(D.values()) + list(LB.values()), 2)
        else: E.eq(D.values(), tc)
        for (h, xh), (v, xv) in itertools.product(H.items(), LT.items()):
            d = abs(h - v)
            E.clause([-xh, -xv, D[d]] if 1 <= d <= s else [-xh, -xv])
            if v < h and 2 * h - v in LT:            # no two top leaves symmetric about the hub
                E.clause([-xh, -xv, -LT[2 * h - v]])
        for d in D: slen[d].append(D[d])
        X[("C2", i)] = C2; X[("C3", i)] = C3; X[("C4", i)] = C4; X[("D", i)] = D
    for grp in (topcells, botcells, colen, slen):
        for v, l in grp.items(): E.eq(l, 1)
    for r in range(J):                               # (P)
        E.eq([X[("h", i)][2 * J - 1 - i + r] for i in range(J) if (2 * J - 1 - i + r) in X[("h", i)]], 1)
    return X, dict(J=J, s=s, T=T, B=B, K=K)


def extract(isTrue, X, info):
    J, s = info["J"], info["s"]
    vals = lambda d: [v for v, x in d.items() if isTrue(x)]
    core = []
    for i in range(J):
        u1, = vals(X[("u1", i)]); b2, = vals(X[("b2", i)]); h, = vals(X[("h", i)])
        leaves = [[True, v] for v in vals(X[("lt", i)])] + [[False, v] for v in vals(X[("lb", i)])]
        core.append([[u1, b2, h], leaves, s + 1 + i])
    return dict(J=J, A=3, q=2, core=core)


def _child(cl, solver, conn):
    from pysat.solvers import Solver
    with Solver(name=solver, bootstrap_with=cl) as S:
        r = S.solve()
        conn.send((r, S.get_model() if r else None))


def run_cnf(cl, solver="cadical195", secs=None):
    """Solve a clause list in a child process (so a timeout can kill it). Returns model list, 'INF' or None."""
    import multiprocessing as mp
    ctx = mp.get_context("fork")
    a, b = ctx.Pipe(False)
    p = ctx.Process(target=_child, args=(cl, solver, b)); p.start()
    if a.poll(secs):
        r, mdl = a.recv(); p.join()
        return mdl if r else "INF"
    p.kill(); p.join()
    return None


def solve_sat(J, s, tops=None, pin=None, setpin=None, extra=None, solver="cadical195", secs=None):
    """Pure SAT. Returns core dict, 'INF', or None (timeout)."""
    E = CNF(); X, info = build(E, J, s, tops, pin, setpin)
    if extra: extra(E, X, info)
    r = run_cnf(E.cl, solver, secs)
    if r is None or r == "INF": return r
    mdl = set(x for x in r if x > 0)
    return extract(lambda x: x in mdl, X, info)


def solve_cp(J, s, tops=None, pin=None, setpin=None, extra=None, secs=60, workers=4, objective=None):
    from ortools.sat.python import cp_model
    E = CPS(); X, info = build(E, J, s, tops, pin, setpin)
    if extra: extra(E, X, info)
    if objective: E.md.Maximize(sum(E.lit(x) for x in objective(X, info)))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = secs; S.parameters.num_workers = workers
    r = S.Solve(E.md)
    if r == cp_model.INFEASIBLE: return "INF"
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    C = extract(lambda x: S.BooleanValue(E.v[x]), X, info)
    C["obj"] = S.ObjectiveValue() if objective else None; C["bound"] = S.BestObjectiveBound() if objective else None
    return C


if __name__ == "__main__":
    import sys, time, json
    sys.path.insert(0, "../stems3")
    from coord_core import ok
    J = int(sys.argv[1]); s = int(sys.argv[2]); mode = sys.argv[3]
    tops = [1] * J if "tb" in sys.argv[4:] else None
    t = time.time()
    C = solve_sat(J, s, tops, solver=mode, secs=600) if mode != "cp" else solve_cp(J, s, tops, secs=600)
    print(J, s, mode, "time %.1f" % (time.time() - t), C if not isinstance(C, dict) else "found",
          isinstance(C, dict) and all(ok(C, M) for M in (2, 3, 5)), flush=True)
