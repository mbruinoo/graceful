"""CP-SAT: growth placement of a rooted tree with the root at label 0.
Tree = nested tuples: a vertex is the tuple of its children. Identical sibling subtrees are
ordered by label (symmetry breaking)."""
from ortools.sat.python import cp_model
from check import check_tree_edges
def sym(J, B, M):
    hub = tuple(() for _ in range(M)); mid = tuple(hub for _ in range(B))
    return tuple(mid for _ in range(J))
def solve(tree, secs=60, workers=4, extra=None):
    verts = []; par = []
    def walk(t, p):
        i = len(verts); verts.append(t); par.append(p)
        kids = [walk(c, i) for c in t]
        return i, kids
    walk(tree, -1)
    n = len(verts); m = n - 1
    md = cp_model.CpModel()
    lab = [md.NewConstant(0)] + [md.NewIntVar(1, m, "") for _ in range(1, n)]
    ln = [None] + [md.NewIntVar(1, m, "") for _ in range(1, n)]
    for v in range(1, n):
        md.AddAbsEquality(ln[v], lab[v] - lab[par[v]])
        if par[v] > 0: md.Add(ln[v] < ln[par[v]])
    md.AddAllDifferent(lab); md.AddAllDifferent(ln[1:])
    kids = {}
    for v in range(1, n): kids.setdefault(par[v], []).append(v)
    for p, ks in kids.items():
        for a, b in zip(ks, ks[1:]):
            if verts[a] == verts[b]: md.Add(lab[a] < lab[b])
    if extra: extra(md, lab, ln, par, verts)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = workers
    r = s.Solve(md)
    if r == cp_model.INFEASIBLE: return None
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return "UNKNOWN"
    L = [s.Value(x) for x in lab]
    err = check_tree_edges(L, [(L[v], L[par[v]]) for v in range(1, n)], 0)
    assert err is None, err
    return L, par
def show_sym(J, B, M, L, par):
    # mids are children of 0; print per mid: mid label, then (hub, leaves)
    kids = {}
    for v in range(1, len(par)): kids.setdefault(par[v], []).append(v)
    out = []
    for x in kids[0]:
        out.append((L[x], [(L[h], sorted(L[l] for l in kids.get(h, []))) for h in kids.get(x, [])]))
    return sorted(out, reverse=True)
