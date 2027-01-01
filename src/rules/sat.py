"""Big awkward trees against two candidates, by SAT (python-sat).

R  (README 38): v of 3 or more neighbours on 0, p another node that is not a leaf of T'. Some graceful labelling of
   T' + y (y a new leaf on p) with v on 0 in which y comes off alone (delete it, close its number: still graceful).
B  (Horton's edge search conjecture): T has a growth placement, here asked with a chosen node r on 0.

python3 sat.py R|B [seconds per tree]      every answer is re-checked from the definition
"""
import os, sys, threading, time, random
from pysat.solvers import Solver

def spider(legs):
    par = []
    for L in legs:
        q = 0
        for _ in range(L):
            par.append(q); q = len(par)
    return par
def comb(k): return list(range(k - 1)) + list(range(k))
def binary(n): return [(i - 1) // 2 for i in range(1, n)]
def busy(chain, leaves):          # a path of `chain` nodes, `leaves` leaves at each of them
    return list(range(chain - 1)) + [i for i in range(chain) for _ in range(leaves)]
def starstars(k, a):              # a centre joined to k stars with a leaves
    par = []
    for _ in range(k):
        par.append(0); h = len(par); par += [h] * a
    return par

def edges_of(par): return [(p, i + 1) for i, p in enumerate(par)]

def solve(par, root0, leaf=None, heap=False, limit=60):
    n = len(par) + 1
    E = edges_of(par)
    top = [0]
    def new():
        top[0] += 1; return top[0]
    x = [[new() for _ in range(n)] for _ in range(n)]
    cl = []
    def amo(lits):
        s = None
        for i, l in enumerate(lits):
            if i == len(lits) - 1:
                if s: cl.append([-l, -s])
                break
            t = new(); cl.append([-l, t])
            if s: cl.append([-s, t]); cl.append([-l, -s])
            s = t
    for u in range(n):
        cl.append(x[u][:]); amo(x[u])
    for l in range(n):
        cl.append([x[u][l] for u in range(n)]); amo([x[u][l] for u in range(n)])
    z = [[None] + [new() for _ in range(n - 1)] for _ in E]
    for e, (a, b) in enumerate(E):
        for i in range(n):
            for j in range(n):
                if i != j: cl.append([-x[a][i], -x[b][j], z[e][abs(i - j)]])
        amo(z[e][1:]); cl.append(z[e][1:])
    for d in range(1, n):
        cl.append([z[e][d] for e in range(len(E))]); amo([z[e][d] for e in range(len(E))])
    cl.append([x[root0][0]])
    # longer[e][t]: length of e is more than t
    def longer():
        D = [[new() for _ in range(n)] for _ in E]
        for e in range(len(E)):
            cl.append([-D[e][n - 1]])
            for t in range(n - 1):
                cl.append([-D[e][t], D[e][t + 1], z[e][t + 1]])
                cl.append([D[e][t], -D[e][t + 1]]); cl.append([D[e][t], -z[e][t + 1]])
        return D
    if leaf is not None:
        f = leaf - 1; y = leaf; D = longer()
        L = [[new() for _ in range(n + 1)] for _ in range(n)]      # label(u) >= k
        for u in range(n):
            cl.append([L[u][0]]); cl.append([-L[u][n]])
            for k in range(n):
                cl.append([-L[u][k], L[u][k + 1], x[u][k]])
                cl.append([L[u][k], -L[u][k + 1]]); cl.append([L[u][k], -x[u][k]])
        for e, (a, b) in enumerate(E):
            if e == f: continue
            G = new()                                               # e passes over y  iff  e is longer than y's edge
            for s in range(n):
                A, B = L[a][s], L[b][s]; c = -x[y][s]
                cl += [[c, -G, A, B], [c, -G, -A, -B], [c, G, -A, B], [c, G, A, -B]]
            for t in range(1, n):
                cl += [[-z[f][t], -G, D[e][t]], [-z[f][t], G, -D[e][t]]]
    if heap:
        D = longer()
        up = {c: i for i, (p, c) in enumerate(E)}                   # tree rooted at node 0
        adj = [[] for _ in range(n)]
        for e, (a, b) in enumerate(E):
            adj[a].append((b, e)); adj[b].append((a, e))
        st = [(root0, None)]
        while st:
            u, pe = st.pop()
            for w, e in adj[u]:
                if e == pe: continue
                if pe is not None:
                    for t in range(1, n):
                        cl.append([-z[e][t], D[pe][t]])
                st.append((w, e))
    with Solver(name="g4", bootstrap_with=cl) as s:
        tm = threading.Timer(limit, s.interrupt); tm.start()
        r = s.solve_limited(expect_interrupt=True); tm.cancel()
        if not r: return r, None
        m = set(l for l in s.get_model() if l > 0)
    lab = [next(l for l in range(n) if x[u][l] in m) for u in range(n)]
    check(E, lab, root0, leaf, heap)
    return True, lab

def graceful(E, lab):
    n = len(E) + 1
    return sorted(lab.values()) == list(range(n)) and sorted(abs(lab[a] - lab[b]) for a, b in E) == list(range(1, n))

def check(E, lab, r, leaf, heap):
    L = dict(enumerate(lab))
    assert graceful(E, L) and lab[r] == 0
    if leaf is not None:
        s = lab[leaf]
        M = {u: l - (l > s) for u, l in L.items() if u != leaf}
        assert graceful([e for e in E if leaf not in e], M)
    if heap:
        for d in range(1, len(E) + 1):          # the edges of length >= d form one piece containing r
            S = [e for e in E if abs(lab[e[0]] - lab[e[1]]) >= d]
            seen = {next(u for u in range(len(lab)) if lab[u] == 0)}
            for _ in S:
                for a, b in S:
                    if a in seen or b in seen: seen |= {a, b}
            assert all(a in seen for a, b in S)

def families():
    yield "legs3x8", spider([8] * 3)
    yield "legs5x5", spider([5] * 5)
    yield "legs8x4", spider([4] * 8)
    yield "legs12x2", spider([2] * 12)
    yield "legs3x12", spider([12] * 3)
    yield "legs4x9", spider([9] * 4)
    yield "comb12", comb(12)
    yield "comb18", comb(18)
    yield "binary15", binary(15)
    yield "binary31", binary(31)
    yield "busy2x12", busy(2, 12)
    yield "busy3x9", busy(3, 9)
    yield "busy6x3", busy(6, 3)
    yield "stars3x7", starstars(3, 7)
    yield "stars5x5", starstars(5, 5)
    yield "stars8x3", starstars(8, 3)

if __name__ == "__main__":
    which, limit = sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 30
    want = sys.argv[3:]
    rng = random.Random(1)
    for name, par in families():
        if want and name not in want: continue
        n = len(par) + 1
        E = edges_of(par)
        deg = [0] * n
        for a, b in E: deg[a] += 1; deg[b] += 1
        t0 = time.time()
        asked = found = none = cut = 0
        bad = []
        if which == "R":
            vs = [v for v in range(n) if deg[v] >= 3]
            ps = [p for p in range(n) if deg[p] >= 2]
            pairs = [(v, p) for v in vs for p in ps if p != v]
        else:
            pairs = [(r, None) for r in range(n)]
        rng.shuffle(pairs)
        for v, p in pairs:
            if time.time() - t0 > float(os.environ.get("BUDGET", 30)): break
            asked += 1
            if which == "R":
                # first among lines that are also growth placements from v (much faster), then among all lines
                r, _ = solve(par + [p], v, leaf=n, heap=True, limit=limit / 4)
                if not r: r, _ = solve(par + [p], v, leaf=n, limit=limit)
            else:
                r, _ = solve(par, v, heap=True, limit=limit)
            if r: found += 1
            elif r is False: none += 1; bad.append((v, p))
            else: cut += 1
        print(f"{which} {name} nodes={n} asked {asked} of {len(pairs)}: found {found}, none {none}, unfinished {cut}"
              f" {bad[:4]} ({time.time()-t0:.0f}s)", flush=True)
