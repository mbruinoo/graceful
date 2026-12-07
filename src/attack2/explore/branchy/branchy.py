#!/usr/bin/env python3
"""Branchy blocks: arms (rooted trees) hung at the vertex labelled 0.

A branchy block at offset m with N edges: every arm root is joined to 0, the arm vertices use exactly the
labels m+1..m+N and the N edges (root edges included) have lengths exactly m+1..m+N.  No order condition.

Library:
  SHAPES                 name -> parent array (vertex 0 is the root, parent[0] = -1)
  check(m, labelled)     independent check from the definition; labelled = list of (parent, labels) per arm
  solve(m, arms, a, ...) CP-SAT: arms = list of parent arrays (non-leaf arms), a = number of leaves
  charge_bound_ok(m, shape_counts, a)  the necessary condition of Theorem Q (REPORT.md)
"""
import sys, itertools
sys.dont_write_bytecode = True

SHAPES = {
    "leaf":   [-1],
    "leg2":   [-1, 0],            # 0-r-x
    "fork":   [-1, 0, 0],         # root with two leaf children (= star c=2 = leg of length 2 with a leaf on its middle)
    "star3":  [-1, 0, 0, 0],
    "star4":  [-1, 0, 0, 0, 0],
    "star5":  [-1, 0, 0, 0, 0, 0],
    "broom":  [-1, 0, 1, 1],      # root - x, two leaves on x (= path root-x-y with a leaf on the middle x)
    "chair":  [-1, 0, 1, 0],      # root with a leaf child and a child x that has a leaf child y
    "leg3":   [-1, 0, 1],
}


def check(m, labelled):
    """labelled: list of (parent array, label list).  Returns None if a branchy block at offset m, else reason."""
    labs, lens = [], []
    for par, lab in labelled:
        if len(par) != len(lab):
            return "size mismatch"
        for v, p in enumerate(par):
            labs.append(lab[v])
            lens.append(lab[v] if p < 0 else abs(lab[v] - lab[p]))
    N = len(labs)
    want = list(range(m + 1, m + N + 1))
    if sorted(labs) != want:
        return "labels are not m+1..m+N"
    if sorted(lens) != want:
        return "lengths are not m+1..m+N"
    return None


def solve(m, arms, a, tlimit=120.0, workers=4, hint=None):
    """arms: list of parent arrays (no single-vertex arms; leaves are given by a).  Returns ('SAT', labelled),
    ('UNSAT', None) or ('UNKNOWN', None)."""
    from ortools.sat.python import cp_model
    N = sum(len(p) for p in arms) + a
    lo, hi = m + 1, m + N
    md = cp_model.CpModel()
    X = []
    labs, lens = [], []
    for i, par in enumerate(arms):
        xs = [md.NewIntVar(lo, hi, f"x{i}_{v}") for v in range(len(par))]
        X.append(xs)
        for v, p in enumerate(par):
            labs.append(xs[v])
            if p < 0:
                lens.append(xs[v])
            else:
                d = md.NewIntVar(lo, hi, f"d{i}_{v}")
                md.AddAbsEquality(d, xs[v] - xs[p])
                lens.append(d)
        # symmetry: sibling leaves ordered
        for p in range(len(par)):
            kids = [v for v in range(len(par)) if par[v] == p and not any(par[w] == v for w in range(len(par)))]
            for u, w in zip(kids, kids[1:]):
                md.Add(xs[u] < xs[w])
    ys = [md.NewIntVar(lo, hi, f"y{j}") for j in range(a)]
    for y1, y2 in zip(ys, ys[1:]):
        md.Add(y1 < y2)
    labs += ys
    lens += ys
    md.AddAllDifferent(labs)
    md.AddAllDifferent(lens)
    tot = N * (lo + hi) // 2
    md.Add(sum(labs) == tot)
    md.Add(sum(lens) == tot)
    # symmetry: identical arms ordered by root label
    for i in range(len(arms) - 1):
        if arms[i] == arms[i + 1]:
            md.Add(X[i][0] < X[i + 1][0])
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = tlimit
    sv.parameters.num_workers = workers
    st = sv.Solve(md)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        out = [(par, [sv.Value(x) for x in X[i]]) for i, par in enumerate(arms)]
        out += [([-1], [sv.Value(y)]) for y in ys]
        r = check(m, out)
        assert r is None, r
        return "SAT", out
    if st == cp_model.INFEASIBLE:
        return "UNSAT", None
    return "UNKNOWN", None


# ---------------------------------------------------------------- the charge bound (Theorem Q)

def patterns(par):
    """All charge multisets of one arm over all orientations of its non-root edges.
    charge(v) = #(arm neighbours below v) - #(arm neighbours above v) - [v is not the root]."""
    n = len(par)
    edges = [(v, par[v]) for v in range(1, n)]
    pats = set()
    for ori in itertools.product((0, 1), repeat=len(edges)):
        q = [0] * n
        for (v, p), o in zip(edges, ori):
            hi_, lo_ = (v, p) if o else (p, v)
            q[hi_] += 1
            q[lo_] -= 1
        for v in range(1, n):
            q[v] -= 1
        pats.add(tuple(sorted(q)))
    # keep only patterns not majorized by another (others can never do better)
    def maj(x, y):  # does x majorize y (same sum)?
        xs, ys = sorted(x, reverse=True), sorted(y, reverse=True)
        s = t = 0
        for i in range(len(xs)):
            s += xs[i]; t += ys[i]
            if s < t:
                return False
        return True
    keep = [p for p in pats if not any(o != p and maj(o, p) for o in pats)]
    return sorted(keep)


def best_charge(m, counts, a):
    """counts: dict shape-name -> number of arms (leaves via a).  Returns (max over orientations of
    sum rank*charge sorted, required value m*(N-r), N, r)."""
    groups = [(patterns(SHAPES[s]), c) for s, c in counts.items() if c > 0]
    N = sum(len(SHAPES[s]) * c for s, c in counts.items()) + a
    r = sum(c for c in counts.values()) + a
    best = None
    # choose how many arms of each shape take each pattern
    def comps(c, k):
        if k == 1:
            yield (c,)
            return
        for i in range(c + 1):
            for rest in comps(c - i, k - 1):
                yield (i,) + rest
    choice_lists = [list(comps(c, len(pats))) for pats, c in groups]
    for choice in itertools.product(*choice_lists):
        q = [0] * a
        for (pats, c), ch in zip(groups, choice):
            for p, n_ in zip(pats, ch):
                q += list(p) * n_
        q.sort()
        val = sum((i + 1) * x for i, x in enumerate(q))
        if best is None or val > best:
            best = val
    return best, m * (N - r), N, r


def charge_bound_ok(m, counts, a):
    best, need, N, r = best_charge(m, counts, a)
    return best >= need and r >= m + 1


if __name__ == "__main__":
    for s, p in SHAPES.items():
        print(s, patterns(p))


# ---------------------------------------------------------------- refined bound Q+ (non-root labels are <= N-1)

def patterns_tagged(par):
    """All (charge, is_root) multisets of one arm over all orientations."""
    n = len(par)
    edges = [(v, par[v]) for v in range(1, n)]
    pats = set()
    for ori in itertools.product((0, 1), repeat=len(edges)):
        q = [0] * n
        for (v, p), o in zip(edges, ori):
            hi_, lo_ = (v, p) if o else (p, v)
            q[hi_] += 1
            q[lo_] -= 1
        for v in range(1, n):
            q[v] -= 1
        pats.add((q[0],) + tuple(sorted(q[1:])))
    return sorted(pats)


def best_charge_plus(m, counts, a):
    """Max of sum rank*charge when non-root vertices must get rank <= N-1-m (their labels are lengths of
    edges inside [m+1, m+N], so at most N-1).  Returns (best or None if infeasible, need)."""
    groups = [(patterns_tagged(SHAPES[s]), c) for s, c in counts.items() if c > 0]
    N = sum(len(SHAPES[s]) * c for s, c in counts.items()) + a
    r = sum(c for c in counts.values()) + a
    need = m * (N - r)
    def comps(c, k):
        if k == 1:
            yield (c,)
            return
        for i in range(c + 1):
            for rest in comps(c - i, k - 1):
                yield (i,) + rest
    best = None
    for choice in itertools.product(*[list(comps(c, len(p))) for p, c in groups]):
        roots, others = [0] * a, []
        for (pats, c), ch in zip(groups, choice):
            for p, n_ in zip(pats, ch):
                for _ in range(n_):
                    roots.append(p[0]); others += list(p[1:])
        if len(roots) < m + 1:
            return None, need
        roots.sort()
        top = roots[-(m + 1):]
        rest = sorted(roots[:-(m + 1)] + others)
        val = sum((i + 1) * x for i, x in enumerate(rest)) + sum((N - m + i) * x for i, x in enumerate(top))
        if best is None or val > best:
            best = val
    return best, need


def charge_plus_ok(m, counts, a):
    best, need = best_charge_plus(m, counts, a)
    return best is not None and best >= need
