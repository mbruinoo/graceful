#!/usr/bin/env python3
"""Method 3: SAT (CaDiCaL through python-sat). Input 'F root par1..parn' lines; prints counts of UNSAT/SAT.
Variables: X[v,l] (node v has label l), Y[e,d] (edge e has difference d); both are permutation matrices.
Equal leaves at one parent are ordered (label of the first < label of the next);
with PLAIN=1 in the environment they are not, and the formula is the bare definition.
usage: python3 satcheck.py PROCESSES < F-lines"""
import sys, os, collections
from multiprocessing import Pool
from pysat.solvers import Cadical153
def job(line):
    t = line.split(); root = int(t[1]) - 1; par = [int(x) - 1 for x in t[2:]]; n = len(par)
    E = [(i, p) for i, p in enumerate(par) if p >= 0]
    X = lambda v, l: v * n + l + 1
    Y = lambda e, d: n * n + e * n + d + 1
    C = [[X(root, 0)]]
    def exactly1(vs):
        C.append(vs); C.extend([-a, -b] for i, a in enumerate(vs) for b in vs[:i])
    for v in range(n): exactly1([X(v, l) for l in range(n)])
    for l in range(n): exactly1([X(v, l) for v in range(n)])
    for e in range(n - 1): exactly1([Y(e, d) for d in range(1, n)])
    for d in range(1, n): exactly1([Y(e, d) for e in range(n - 1)])
    for e, (u, w) in enumerate(E):
        for a in range(n):
            for b in range(n):
                if a != b: C.append([-X(u, a), -X(w, b), Y(e, abs(a - b))])
            for d in range(1, n):
                C.append([-Y(e, d), -X(u, a)] + [X(w, b) for b in (a - d, a + d) if 0 <= b < n])
                C.append([-Y(e, d), -X(w, a)] + [X(u, b) for b in (a - d, a + d) if 0 <= b < n])
    deg = collections.Counter(x for e in E for x in e); lv = collections.defaultdict(list)
    for u, w in E:
        for x, y in ((u, w), (w, u)):
            if deg[x] == 1 and x != root: lv[y].append(x)
    for L in [] if os.environ.get("PLAIN") else lv.values():
        for x, y in zip(L, L[1:]):
            for a in range(n):
                for b in range(a): C.append([-X(x, a), -X(y, b)])
    with Cadical153(bootstrap_with=C) as s: return n, s.solve()
if __name__ == "__main__":
    L = [l for l in sys.stdin if l.startswith("F ")]; r = collections.Counter()
    with Pool(int(sys.argv[1]) if len(sys.argv) > 1 else 2) as p:
        for x in p.imap_unordered(job, L): r[x] += 1
    for (n, s), k in sorted(r.items()): print(f"n={n} {'SAT' if s else 'UNSAT'} {k}", flush=True)
