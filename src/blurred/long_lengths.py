"""EXACT_SPLIT.md section 5: a length >= n-t needs a hub within t of an end. 2*max_t(t - core edges that long - leaves there) against the misses of one_plan7."""
import random
from one_plan import plan
from one_plan4 import split_graceful
def bound(par, c, lab, n):
    N = len(par); core = [abs(lab[v]-lab[par[v]]) for v in range(1, N)]; best = 0
    for t in range(1, n):
        m = sum(min(c[v], max(0, t-lab[v])+max(0, t-(n-1-lab[v]))) for v in range(N))
        best = max(best, t-sum(x >= n-t for x in core)-m)
    return 2*best
def go(name, par, g, p, c):
    N = len(par); n = N+sum(c); spread = [x*(n-1)//(N-1) for x in g]
    F = plan(par, c, [x >= p for x in g], 0, lab=spread)[3]
    order = sorted(range(N), key=lambda v: -c[v]); heavy = [0]*N        # same places, heaviest hubs outermost (core lengths then no longer planned)
    for i, x in enumerate(sorted(spread, key=lambda x: min(x, n-1-x))): heavy[order[i]] = x
    print(f"{name:40s} n={n:4d} misses {F:6.2f}  lower bound {bound(par, c, spread, n):3d}  bound with the heaviest hubs outermost {bound(par, c, heavy, n):3d}", flush=True)
for s in (1, 2, 4):
    rng = random.Random(s); par = [None]+[rng.randrange(v) for v in range(1, 14)]; g, p = split_graceful(par, rng)
    for kind in ("equal", "random", "skew"):
        w = [1 if kind == "equal" else rng.random() if kind == "random" else rng.paretovariate(1.0) for _ in par]
        go(f"random core 14 seed {s}, {kind} leaves", par, g, p, [int(420*x/sum(w)) for x in w])
N = 40; par = [None]+list(range(N-1)); g = [N-1-v//2 if v % 2 else v//2 for v in range(N)]
for big in (0, 20, 10):
    c = [5]*N; c[big] += 300; go(f"path core 40, one with 300 more (g={g[big]})", par, g, (N+1)//2, c)
