import random
from collections import Counter
from ortools.sat.python import cp_model
from cons import *

def find_perm(vals):
    """sigma, pi lists (index aligned with vals) bijections of [1,N] with pi-sigma=vals, or None"""
    N = len(vals)
    mdl = cp_model.CpModel()
    sg = [mdl.NewIntVar(1, N, "") for _ in range(N)]
    pi = [mdl.NewIntVar(1, N, "") for _ in range(N)]
    mdl.AddAllDifferent(sg); mdl.AddAllDifferent(pi)
    for i, v in enumerate(vals): mdl.Add(pi[i] - sg[i] == v)
    s = cp_model.CpSolver(); s.parameters.num_workers = 1
    r = s.Solve(mdl)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE): return [s.Value(x) for x in sg], [s.Value(x) for x in pi]
    return None

def seams(edges, m):
    out = []
    for p in range(0, m):
        cl = sorted(abs(a - b) for a, b in edges if (a <= p) != (b <= p))
        if not cl: continue
        tau = m - len(cl)
        if cl == list(range(tau + 1, m + 1)): out.append((p, tau))
    return out

def parent_edges(edges):
    """rooted at 0: child -> parent map"""
    adj = {}
    for a, b in edges: adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    par = {0: None}; st = [0]
    while st:
        v = st.pop()
        for w in adj[v]:
            if w not in par: par[w] = v; st.append(w)
    return par

def eligible_hubs(edges, m, p, hubs):
    par = parent_edges(edges)
    return [h for h in hubs if h <= p and (par[h] <= p) != (h <= p)]

def insert_row(edges, m, p, tau, bs, sg, pi):
    """Lemma U.1 literally."""
    k = len(bs)
    f = lambda x: x + k if x > p else x
    new = [(f(a), f(b)) for a, b in edges]
    for b, q in zip(bs, pi): new.append((b, p + q))
    return new, m + k

bad = 0
# ---- U.2: predicted seams in dealt region vs actual
rnd = random.Random(3)
def hubs_of(core): return [c[3] for c in core]
cases = 0
for J in [5, 7, 9, 11]:
    for trial in range(25):
        k = (J - 1) // 2
        # random sizes via U6/U5 builders
        sz = [rnd.randint(2, 6) for _ in range(J)]
        r = None
        for _ in range(2000):
            sz = [rnd.randint(2, 5) for _ in range(J)]
            c = Counter(sz)
            if sum(1 for v in c if c[v] % 2) != 1: continue
            r = build_U6(J, sz)
            if r not in (None, "BALANCE_FAIL"): break
            r = None
        if r is None: continue
        core, dealt = r
        edges, m = build_edges(J, core, dealt)
        assert check_placement(J, sz, edges, m) is None
        D = len(dealt)
        # rho from dealt leaves: position order is by pi; need sigma. recompute: sigma = pi - 2h
        # (the row is a single permutation: reconstruct from displacement)
        B, s = 4 * J, 2 * J
        pairs = sorted((c - B, c - B - 2 * (i - k)) for i, c in dealt)  # (pi, sigma)
        rho = {sg: pi for pi, sg in pairs}
        pred = set()
        for j in range(0, D + 1):
            if all(rho[x] <= j for x in range(1, j + 1)): pred.add((B + j, s + j))
        act = set(x for x in seams(edges, m) if B <= x[0] <= B + D)
        if pred != act: bad += 1; print("U2 mismatch", J, sz, sorted(pred ^ act))
        # eligibility of every hub at each predicted seam
        hubs = hubs_of(core)
        for (p, tau) in pred:
            el = eligible_hubs(edges, m, p, hubs)
            if len(el) != J: bad += 1; print("eligibility fail", J, p)
        cases += 1
print("U.2 seam prediction vs scan: cases", cases, "bad", bad)

# ---- U.1: insert rows at predicted seams with random eligible multisets
ins = 0; tried = 0
for J, core0 in [(5, odd_core(5)), (7, odd_core(7)), (9, odd_core(9))] + [(8, load_even_certs("../explore/a4even/certs_A4even.jsonl")[8])]:
    for trial in range(60):
        k_ = 2
        edges, m = build_edges(J, core0, [])
        hubs = [c[3] for c in core0]
        for step in range(3):
            sl = [x for x in seams(edges, m) if 4 * J <= x[0] <= m - 2 * J]
            p, tau = rnd.choice(sl)
            c = p - tau
            el = eligible_hubs(edges, m, p, hubs)
            assert len(el) == J, ("not all eligible", J, p)
            # random multiset with sum of shifts zero
            for _t in range(500):
                n = rnd.randint(1, 8)
                bs = [rnd.choice(el) for _ in range(n)]
                if sum(b - c for b in bs) != 0: continue
                res = find_perm([b - c for b in bs]); tried += 1
                if res: break
            else: continue
            sg, pi = res
            new, m2 = insert_row(edges, m, p, tau, bs, sg, pi)
            # hub labels > p unaffected since hubs <= p
            err = check_placement(J, None or [0], new, m2) if False else None
            # hub sizes check: compute from graph generically
            adj = {}
            for a, b in new: adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
            # growth + lengths + labels via check with sizes inferred
            deg0 = len(adj[0])
            sizes = []
            for s_ in adj[0]:
                cur, prev = s_, 0
                for _d in range(3):
                    nx = [x for x in adj[cur] if x != prev][0]; prev, cur = cur, nx
                sizes.append(len(adj[cur]) - 1)
            err = check_placement(J, sizes, new, m2)
            if err: bad += 1; print("U1 FAIL", J, p, tau, bs, err)
            # new seams
            sm = set(seams(new, m2))
            if (p, tau) not in sm or (p + len(bs), tau + len(bs)) not in sm: bad += 1; print("U1 seam claim fail", J, p, tau)
            edges, m = new, m2; ins += 1
print("U.1 insertions checked:", ins, "(multisets tested for DM:", tried, ") bad", bad)
