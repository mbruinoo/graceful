# Removal rule, measured on EVERY graceful tree placement with n vertices (labels 0..n-1, bracket of length d at a_d).
# Leaf rule (claim): leaf v with bracket length r can be removed (close cell v, rest graceful)  iff
#   the brackets passing over v are exactly the brackets longer than r.
# Counts: placements; with a removable leaf; with a removable 2-leg; with neither.  Also checks the claim on every leaf.
import sys, itertools
def run(n):
    m = n - 1; tot = leaf = leg = none = 0; bad = 0
    for pos in itertools.product(*[range(n - d) for d in range(1, m + 1)]):
        E = [(pos[d - 1], pos[d - 1] + d) for d in range(1, m + 1)]
        par = list(range(n))
        def f(x):
            while par[x] != x: par[x] = par[par[x]]; x = par[x]
            return x
        ok = True
        for a, b in E:
            ra, rb = f(a), f(b)
            if ra == rb: ok = False; break
            par[ra] = rb
        if not ok: continue
        tot += 1; adj = [[] for _ in range(n)]
        for a, b in E: adj[a].append(b); adj[b].append(a)
        def good(dele):
            mp = {}; k = 0
            for x in range(n):
                if x not in dele: mp[x] = k; k += 1
            L = [abs(mp[a] - mp[b]) for a, b in E if a in mp and b in mp]
            return len(set(L)) == len(L)
        hl = hg = False
        for v in range(n):
            if len(adj[v]) != 1: continue
            w = adj[v][0]; r = abs(v - w); g = good({v})
            over = {b - a for a, b in E if a < v < b}; rule = over == set(range(r + 1, m + 1))
            if g != rule: bad += 1
            hl |= g
            if len(adj[w]) == 2 and n > 3: hg |= good({v, w})
        leaf += hl; leg += hg; none += not (hl or hg)
    print(f"n={n}: tree placements {tot}; removable leaf {leaf} ({100*leaf/tot:.1f}%); removable 2-leg {leg} ({100*leg/tot:.1f}%); neither {none} ({100*none/tot:.1f}%); leaf-rule mismatches {bad}", flush=True)
for n in range(4, int(sys.argv[1]) + 1): run(n)
