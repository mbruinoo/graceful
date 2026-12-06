"""Referee Q's own CP-SAT model of README 22 core data (hypotheses T,B,S,K,P,O),
with n = number of opposite leaves fixed.  Optional: fixed paths, full layers."""
from ortools.sat.python import cp_model

def build(J, A, q, n, paths=None, layers=False, opp_per_stem=None):
    s = J * q - n
    hubtop = A % 2 == 1
    ntop_path = (A + 1) // 2 * J
    T = ntop_path + (s if hubtop else n)
    B = J * (A + q) - T
    K = J * (A + q) - s
    if T < 1 or B < 0: return None
    m = cp_model.CpModel()
    c = [[None] + [m.NewIntVar(0 if k % 2 else 1, (T - 1) if k % 2 else B, f"c{j}_{k}") for k in range(1, A + 1)] for j in range(J)]
    gids, vals, V = [], [], []
    leaves = []
    for j in range(J):
        cj = [0] + c[j][1:]
        for k in range(1, A + 1):
            gids.append(cj[k] if k % 2 else cj[k] + (T - 1))
            vals.append(cj[k - 1] + cj[k])
            if k >= 3: m.Add(cj[k] > cj[k - 2])
            if layers: m.AddLinearConstraint(cj[k - 1] + cj[k], (k - 1) * J, k * J - 1)
        h = cj[A]
        Lj = []
        for i in range(q):
            o = m.NewBoolVar(f"o{j}_{i}")
            x = m.NewIntVar(0, max(T, B), f"x{j}_{i}")
            bot = o if hubtop else o.Not()          # leaf on bottom side?
            m.Add(x >= 1).OnlyEnforceIf(bot); m.Add(x <= B).OnlyEnforceIf(bot)
            m.Add(x <= T - 1).OnlyEnforceIf(bot.Not())
            g = m.NewIntVar(0, T + B - 1, f"g{j}_{i}")
            m.Add(g == x + (T - 1)).OnlyEnforceIf(bot); m.Add(g == x).OnlyEnforceIf(bot.Not())
            gids.append(g)
            d = m.NewIntVar(-(T + B), T + B, f"d{j}_{i}"); m.Add(d == h - x)
            ad = m.NewIntVar(0, T + B, f"ad{j}_{i}"); m.AddAbsEquality(ad, d)
            v = m.NewIntVar(0, K + s - 1, f"v{j}_{i}")
            m.Add(v == h + x).OnlyEnforceIf(o); m.Add(v <= K - 1).OnlyEnforceIf(o)
            m.Add(v == K - 1 + ad).OnlyEnforceIf(o.Not()); m.Add(ad >= 1).OnlyEnforceIf(o.Not())
            if A >= 2: m.Add(x > cj[A - 1]).OnlyEnforceIf(o)
            vals.append(v); Lj.append((o, x, g))
        for i in range(q - 1): m.Add(Lj[i][2] < Lj[i + 1][2])
        if opp_per_stem is not None:
            m.Add(sum(o for o, x, g in Lj) == opp_per_stem[j])
        leaves.append(Lj)
        dl = m.NewIntVar(s + 1, s + J, f"dl{j}")
        V.append((dl, h))
    m.Add(sum(o for Lj in leaves for o, x, g in Lj) == n)
    m.AddAllDifferent(gids); m.AddAllDifferent(vals)
    m.AddAllDifferent([dl for dl, h in V])
    lo = T if hubtop else B + 1
    nx = [m.NewIntVar(lo, lo + J - 1, f"nx{j}") for j in range(J)]
    for j, (dl, h) in enumerate(V): m.Add(nx[j] == h + dl)
    m.AddAllDifferent(nx)
    if paths is not None:
        for j in range(J):
            for k in range(1, A + 1): m.Add(c[j][k] == paths[j][k - 1])
    else:
        for j in range(J - 1): m.Add(c[j][1] < c[j + 1][1])
    def extract(solver):
        core = []
        for j in range(J):
            p = tuple(solver.Value(c[j][k]) for k in range(1, A + 1))
            L = [(not solver.Value(o), solver.Value(x)) for o, x, g in leaves[j]]
            core.append((p, L, solver.Value(V[j][0])))
        return core
    return m, extract

class Coll(cp_model.CpSolverSolutionCallback):
    def __init__(self, extract, cap, fn):
        super().__init__(); self.ex = extract; self.cap = cap; self.k = 0; self.fn = fn
    def on_solution_callback(self):
        self.fn(self.ex(self)); self.k += 1
        if self.k >= self.cap: self.StopSearch()

def solve(model, tl, workers=4, enum=False, cb=None):
    solver = cp_model.CpSolver(); solver.parameters.max_time_in_seconds = tl
    if enum:
        solver.parameters.enumerate_all_solutions = True; solver.parameters.num_workers = 1
        st = solver.Solve(model, cb)
    else:
        solver.parameters.num_workers = workers; st = solver.Solve(model)
    return solver, solver.StatusName(st)
