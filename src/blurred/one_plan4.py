"""Random trees as cores, numbered so that their lengths form solid blocks (graceful, split at p, every edge across the
split longer than every edge on one side), then stretched to the two ends.  Do the leaves split exactly?
python3 one_plan4.py 0|1|2|3 > one_plan4_N.out"""
import sys, random
from one_plan import *
def split_graceful(par, rng, tries=60, steps=200000):
    N = len(par); E = [(par[v], v) for v in range(1, N)]; inc = [[] for _ in range(N)]; col = [0]*N
    for k, (u, v) in enumerate(E): inc[u].append(k); inc[v].append(k); col[v] = 1-col[u]
    for t in range(tries):
        g = list(range(N)); rng.shuffle(g)
        p = rng.choice([col.count(0), col.count(1), max(1, N//2), max(1, N//2-1), min(N-1, N//2+1)])
        def cost():
            ln = [abs(g[u]-g[v]) for u, v in E]
            m = sum((g[u] < p) == (g[v] < p) for u, v in E)
            return N-1-len(set(ln))+sum(((g[u] < p) == (g[v] < p)) != (l <= m) for (u, v), l in zip(E, ln))
        cur = cost()
        for it in range(steps//tries*4):
            if not cur: return g, p
            i, j = rng.sample(range(N), 2); g[i], g[j] = g[j], g[i]; new = cost()
            if new <= cur or rng.random() < .0005: cur = new
            else: g[i], g[j] = g[j], g[i]
    return None
if __name__ == "__main__":
    job = int(sys.argv[1]); N = [8, 11, 14, 17][job]
    for s in range(12):
        rng = random.Random(100*job+s)
        par = [None]+[rng.randrange(v) for v in range(1, N)]
        got = split_graceful(par, rng)
        if not got: print(f"core {N} seed {s}: no split labelling found", flush=True); continue
        g, p = got; lv = ["equal", "random", "skew", "one side"][s % 4]
        w = [1]*N if lv in ("equal", "one side") else [rng.random() if lv == "random" else rng.paretovariate(1.0) for _ in range(N)]
        if lv == "one side": w = [x*(g[v] >= p) for v, x in enumerate(w)]
        c = [int(30*N*x/sum(w)) for x in w]; n = N+sum(c)
        lab = [x if x < p else x+n-N for x in g]
        _, _, share, F = plan(par, c, [x >= p for x in g], s, lab=lab)
        same = sum((g[par[v]] < p) == (g[v] < p) for v in range(1, N))
        print(f"core {N} seed {s:2d} {lv:8s} leaves n={n} p={p} same-side edges={same} low-leaf share={share:.2f} missing={F:.2f}", flush=True)
