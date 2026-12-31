"""One plan, a scan (notes/briefs/2026-12-31_one_plan_grid.md).  python3 one_plan.py > one_plan.out   (numpy, scipy)
Core = the inner nodes, numbered for good in the k lowest and the highest numbers, core edge lengths all different.
Leaves are split into fractions: x[h,b] = share of number b that is a leaf of hub h.  Every free number used once,
every hub gets its count, every length the core left free used once up to a slack; the slack total is minimised.
The value returned is the total missing-or-surplus length mass (0 = an exact plan)."""
import numpy as np, random
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

def core_numbers(par, c, side, n, rng):
    """side[v]=0 low, 1 high; hill-climb until all core edge lengths differ."""
    N = len(par); low = [v for v in range(N) if not side[v]]; high = [v for v in range(N) if side[v]]
    lab = {}
    for i, v in enumerate(low): lab[v] = i
    for i, v in enumerate(high): lab[v] = n-1-i
    E = [(par[v], v) for v in range(1, N)]; inc = [[] for _ in range(N)]
    for k, (u, v) in enumerate(E): inc[u].append(k); inc[v].append(k)
    ln = [abs(lab[u]-lab[v]) for u, v in E]; cnt = {}
    for l in ln: cnt[l] = cnt.get(l, 0)+1
    bad = sum(x-1 for x in cnt.values() if x > 1)
    for it in range(400000):
        if not bad: break
        g = low if (rng.random() < len(low)/N and len(low) > 1) or len(high) < 2 else high
        u, v = rng.sample(g, 2); ks = set(inc[u]+inc[v]); old = {k: ln[k] for k in ks}
        lab[u], lab[v] = lab[v], lab[u]; d = 0
        def move(k, new):
            nonlocal d
            o = ln[k]; cnt[o] -= 1; d -= cnt[o] > 0; d += cnt.get(new, 0) > 0; cnt[new] = cnt.get(new, 0)+1; ln[k] = new
        for k in ks: move(k, abs(lab[E[k][0]]-lab[E[k][1]]))
        if d <= 0: bad += d
        else:
            lab[u], lab[v] = lab[v], lab[u]
            for k in ks: move(k, old[k])
    return [lab[v] for v in range(N)], ln, bad

def plan(par, c, side, seed=0, C=None, lab=None):
    rng = random.Random(seed); N = len(par); n = N+sum(c)
    if lab is None: lab, ln, bad = core_numbers(par, c, side, n, rng)
    else: ln, bad = [abs(lab[par[v]]-lab[v]) for v in range(1, N)], 0
    used = set(lab); free = [b for b in range(n) if b not in used]; M = len(free)
    hubs = [v for v in range(N) if c[v]]; H = len(hubs)
    taken = np.zeros(n)
    for l in ln: taken[l] += 1
    lens = np.maximum(1-taken[1:], 0)
    B = np.array(free); A = np.array([lab[h] for h in hubs])
    L = np.abs(B[None, :]-A[:, None]).ravel(); V = H*M
    hi = np.repeat(np.arange(H), M); bi = np.tile(np.arange(M), H)
    rows = np.concatenate([hi, H+bi, H+M+L-1, H+M+np.arange(n-1), H+M+np.arange(n-1)])
    cols = np.concatenate([np.arange(V)]*3+[V+np.arange(n-1), V+n-1+np.arange(n-1)])
    vals = np.concatenate([np.ones(3*V+n-1), -np.ones(n-1)])
    Aeq = coo_matrix((vals, (rows, cols)), shape=(H+M+n-1, V+2*(n-1))).tocsr()
    beq = np.concatenate([[c[h] for h in hubs], np.ones(M), lens])
    cost = np.concatenate([np.zeros(V), np.ones(2*(n-1))])
    ub = None if C is None else np.repeat([C*c[h]/M for h in hubs], M)
    bounds = np.zeros((len(cost), 2)); bounds[:, 1] = np.inf
    if ub is not None: bounds[:V, 1] = ub
    R = linprog(cost, A_eq=Aeq, b_eq=beq, bounds=bounds, method=("highs-ipm" if H*M > 6000 else "highs"), options={"time_limit": 60})
    F = R.fun if R.status == 0 else float("nan")
    share = sum(c[v] for v in range(N) if not side[v])/max(1, sum(c))
    return n, bad, share, F

def balance(par, c, rng, flip_unit):
    """choose sides: each unit (a subtree flipped as a whole) gets an orientation, low leaf weight near half."""
    N = len(par); dep = [0]*N; unit = [0]*N
    for v in range(1, N):
        dep[v] = dep[par[v]]+1; unit[v] = v if flip_unit(v, dep[v]) else unit[par[v]]
    W = {}
    for v in range(N): W.setdefault(unit[v], [0, 0]); W[unit[v]][dep[v] % 2] += c[v]
    flip = {}; diff = 0
    for u in sorted(W, key=lambda u: -abs(W[u][0]-W[u][1])):
        d = W[u][0]-W[u][1]; f = 1 if diff*d > 0 else 0 if diff*d < 0 else rng.randrange(2)
        flip[u] = f; diff += -d if f else d
    return [(dep[v]+flip[unit[v]]) % 2 for v in range(N)]

def star(d): return [None]+[0]*d
def dary(d, e): return [None]+[0]*d+[1+i for i in range(d) for _ in range(e)]

def run(name, par, c, side=None, unit=lambda v, d: d == 1, seed=0, Cs=(2,)):
    rng = random.Random(seed)
    if side is None: side = balance(par, c, rng, unit)
    n, bad, share, F = plan(par, c, side, seed)
    out = f"{name:44s} n={n:5d} core={len(par):3d} low-leaf share={share:.2f} core clashes={bad} missing={F:8.2f}"
    for C in Cs:
        out += f" | spread C={C}: {plan(par, c, side, seed, C)[3]:8.2f}"
    print(out, flush=True)

if __name__ == "__main__":
    rng = random.Random(1)
    for N in (3, 4, 6, 10, 20, 30, 50):
        r = max(3, 600//N)
        run(f"{N} equal stars of {r} leaves", star(N), [0]+[r]*N)
    for N in (6, 20, 40):
        run(f"{N} stars, random sizes", star(N), [0]+[rng.randint(1, 1200//N) for _ in range(N)])
    run("one star of 500, 20 stars of 3", star(21), [0, 500]+[3]*20)
    run("stars of sizes 1,2,4,...,256", star(9), [0]+[2**i for i in range(9)])
    run("two hubs, 25 pieces (stars) each", dary(2, 25), [0, 0, 0]+[rng.randint(1, 20) for _ in range(50)], unit=lambda v, d: d <= 2)
    for d, e, r in ((3, 3, 40), (5, 5, 16), (8, 8, 8), (10, 10, 5)):
        run(f"pieces of pieces {d} x {e}, {r} leaves", dary(d, e), [0]*(1+d)+[r]*(d*e), Cs=(2, 4))
    run("pieces of pieces 6 x 6, random leaves", dary(6, 6), [0]*7+[rng.randint(1, 25) for _ in range(36)], Cs=(2, 4))
    for k, r in ((20, 20), (40, 10)):
        run(f"huge star beside a path of {k}, {r*k} leaves", [None]+list(range(k-1)), [r*k]+[0]*(k-1), unit=lambda v, d: True)
        run(f"path of {k}, {r} leaves at each node", [None]+list(range(k-1)), [r]*k)
    run("spider, 200 legs of 2 nodes", star(200), [0]+[1]*200)
    run("control: 10 stars, all hubs on one side", star(10), [0]+[60]*10, side=[0]+[1]*10)
