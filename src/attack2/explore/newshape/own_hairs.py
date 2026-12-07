"""Hairs on any graceful tree. Base: a random tree placement on m edges (bracket d sits at some
position i, joining i and i+d, labels 0..m; kept if it is a tree) -- an arbitrary gracefully
labelled tree, usually not a spider. Top: a top block of k legs (length 2: k = 2m+1, 2m+2;
length 3: k = 2m+1) at offset m from own_tb (search), hung from the vertex labelled 0.
Check from the definition: labels 0..n once, edge lengths 1..n once, connected."""
import random, subprocess, sys
def tree_ok(edges, n):
    par = list(range(n+1))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for a, b in edges:
        a, b = f(a), f(b)
        if a == b: return False
        par[a] = b
    return len(edges) == n
import functools
def top(m, legs): return _top(m, tuple(legs))
@functools.lru_cache(None)
def _top(m, legs):
    out = subprocess.run(["/tmp/own_tb", str(m)] + [str(l) for l in legs], capture_output=True, text=True, timeout=120).stdout
    line = [l for l in out.splitlines() if l.startswith("SAT")]
    if not line: return None
    return [[int(x) for x in p.split()] for p in line[0][3:].replace(")", "").split("(") if p.strip()]
random.seed(7); done = 0; nonspider = 0
for m in range(2, 7):
    for trial in range(12):
        while True:
            base = [(i, i+d) for d in range(1, m+1) for i in [random.randint(0, m-d)]]
            if tree_ok(base, m): break
        deg = {}
        for a, b in base: deg[a] = deg.get(a, 0)+1; deg[b] = deg.get(b, 0)+1
        if sum(1 for v in deg.values() if v >= 3) >= 2 or (deg[0] < max(deg.values()) and max(deg.values()) >= 3): nonspider += 1
        for legs in ([2]*(2*m+1), [2]*(2*m+2), [3]*(2*m+1)):
            if sum(legs) > 60: continue
            t = top(m, legs)
            assert t is not None, (m, legs)
            edges = list(base)
            for p in t:
                prev = 0
                for v in p: edges.append((prev, v)); prev = v
            n = m + sum(legs)
            assert tree_ok(edges, n)
            assert sorted({v for e in edges for v in e}) == list(range(n+1))
            assert sorted(abs(a-b) for a, b in edges) == list(range(1, n+1)), (m, legs)
            done += 1
print("checked", done, "trees; bases that are not spiders centred at 0:", nonspider, "of", 5*12)
