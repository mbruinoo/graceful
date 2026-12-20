#!/usr/bin/env python3
"""Exact solver for Conjecture G (GRAPHICAL.md): given nonincreasing b on 0..M-1, find t.

x[d][i] = 1 iff i < t_d  (d = 1..M-1, i = 0..M-d-1), monotone in i,
deg(j) = sum_d x[d][j] + sum_{d<=j} x[d][j-d] = b_j.

Usage: python3 gsat.py hunt M count timelimit seed      # random families
       python3 gsat.py one b0,b1,...                      # solve one
"""
import sys, random, time
from ortools.sat.python import cp_model


def eg(b):
    b = sorted(b, reverse=True)
    n = len(b)
    if sum(b) % 2: return False
    s = 0
    for k in range(1, n + 1):
        s += b[k - 1]
        if s > k * (k - 1) + sum(min(x, k) for x in b[k:]): return False
    return True


def hh(b):
    """Havel-Hakimi, independent graphicality check."""
    b = sorted(b, reverse=True)
    while b and b[0] > 0:
        d = b.pop(0)
        if d > len(b): return False
        for i in range(d):
            b[i] -= 1
            if b[i] < 0: return False
        b.sort(reverse=True)
    return all(x == 0 for x in b)


def solve(b, tl=60.0, workers=4):
    M = len(b)
    m = cp_model.CpModel()
    x = {}
    for d in range(1, M):
        for i in range(M - d):
            x[d, i] = m.NewBoolVar('')
            if i: m.AddImplication(x[d, i], x[d, i - 1])
    for j in range(M):
        terms = [x[d, j] for d in range(1, M - j)] + [x[d, j - d] for d in range(1, j + 1)]
        m.Add(sum(terms) == b[j])
    # symmetry-free; add a cheap redundant: number of nonempty rods = b0 (already deg 0)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_workers = workers
    r = s.Solve(m)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        t = [0] + [sum(s.Value(x[d, i]) for i in range(M - d)) for d in range(1, M)]
        return 'sol', t
    if r == cp_model.INFEASIBLE: return 'inf', None
    return 'timeout', None


def degs(t, M):
    deg = [0] * M
    for d in range(1, M):
        for i in range(t[d]):
            deg[i] += 1; deg[i + d] += 1
    return deg


# ---------- generators ----------
def g_gnp(M, R):
    p = R.choice([0.03, 0.1, 0.3, 0.5, 0.7, 0.9, 0.97])
    deg = [0] * M
    for i in range(M):
        for j in range(i + 1, M):
            if R.random() < p: deg[i] += 1; deg[j] += 1
    return deg


def g_tree(M, R):
    pr = [R.randrange(M) for _ in range(M - 2)]
    deg = [1] * M
    for v in pr: deg[v] += 1
    return deg


def g_regularish(M, R):
    k = R.randrange(1, M)
    if k * M % 2: k -= 1 if k > 1 else -1
    b = [k] * M
    # perturb by a few random Robin Hood transfers
    for _ in range(R.randrange(0, 4)):
        i, j = sorted(R.sample(range(M), 2))
        c = b[:]; c[i] += 1; c[j] -= 1
        c.sort(reverse=True)
        if c[-1] >= 0 and c[0] <= M - 1 and eg(c): b = c
    return b


def threshold(M, R):
    # random creation sequence: add isolated (0) or dominating (1) vertex
    deg = [0]
    for v in range(1, M):
        if R.random() < 0.5:
            deg = [x + 1 for x in deg] + [v]
        else:
            deg = deg + [0]
    return deg


def transfers(b, k, R):
    b = sorted(b, reverse=True)
    M = len(b)
    for _ in range(k):
        for _try in range(50):
            i, j = sorted(R.sample(range(M), 2))
            c = b[:]; c[i] -= 1; c[j] += 1
            if c == sorted(c, reverse=True) and c != b: b = c; break
    return b


def g_nearthresh(M, R):
    return transfers(threshold(M, R), R.randrange(1, 6), R)


def g_egtight1(M, R):
    return transfers(threshold(M, R), 1, R)


def g_runs(M, R):
    for _ in range(1000):
        nr = R.randrange(1, 5)
        cuts = sorted(R.sample(range(1, M), nr - 1))
        lens = [a - b for a, b in zip(cuts + [M], [0] + cuts)]
        vals = sorted(R.sample(range(0, M), nr), reverse=True)
        b = [v for v, l in zip(vals, lens) for _ in range(l)]
        if eg(b) and b[-1] >= 0: return b
    return None


def g_kk1(M, R):
    k = R.randrange(1, M)
    a = R.randrange(0, M + 1)
    b = [k] * a + [k - 1] * (M - a)
    if sum(b) % 2: b = [k] * (a + 1) + [k - 1] * (M - a - 1) if a < M else b
    return b if eg(b) else None


FAM = {'gnp': g_gnp, 'tree': g_tree, 'regular': g_regularish, 'nearthr': g_nearthresh,
       'egtight1': g_egtight1, 'runs': g_runs, 'k,k-1': g_kk1}

if __name__ == '__main__':
    if sys.argv[1] == 'one':
        b = list(map(int, sys.argv[2].split(',')))
        print(eg(b), solve(b))
        sys.exit()
    M, cnt, tl, seed = int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
    fams = sys.argv[6].split(',') if len(sys.argv) > 6 else list(FAM)
    R = random.Random(seed)
    for name in fams:
        tally = {'sol': 0, 'inf': 0, 'timeout': 0}
        tt = 0; tmax = 0
        for _ in range(cnt):
            b = None
            while b is None: b = FAM[name](M, R)
            b = sorted(b, reverse=True)
            assert eg(b) == hh(b) and eg(b), b
            t0 = time.time()
            r, t = solve(b, tl)
            dt = time.time() - t0; tt += dt; tmax = max(tmax, dt)
            if r == 'sol': assert degs(t, M) == b
            if r == 'inf':
                r2, _ = solve(b, tl * 4, 1)
                print('INFEASIBLE', name, M, b, 'resolve:', r2, flush=True)
            if r == 'timeout': print('TIMEOUT', name, M, b, flush=True)
            tally[r] += 1
        print(f'M={M} {name:9s} {tally} avg {tt/cnt:.2f}s max {tmax:.2f}s', flush=True)
