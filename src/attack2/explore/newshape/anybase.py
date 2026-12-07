"""Stacking on any base. Base = spider with legs L1..Lr (m = sum) that has a valid deal
(centre 0, labels 1..m once, edge lengths 1..m once, lengths decreasing outward on each leg).
Top = explicit top block of k legs of length 2 at offset m. Check the whole tree is graceful, from the definition."""
import sys
sys.path.insert(0, "../window"); sys.path.insert(0, "../cpsum"); sys.path.insert(0, "../topblock3")
import even, r3
from cpsum import solve
from frame import frame
def find_deal(legs):
    m = sum(legs); r = len(legs)
    tips = [0]*r; cnt = [0]*r; last = [m+1]*r; used = [False]*(m+1); used[0] = True
    paths = [[] for _ in legs]
    def rec(d):  # place edge length d, longest first: growth order
        if d == 0: return True
        seen = set()
        for j in range(r):
            if cnt[j] == legs[j]: continue
            key = (tips[j], legs[j]-cnt[j]) if cnt[j] == 0 else None
            if key is not None:
                if key in seen: continue
                seen.add(key)
            for v in (tips[j]+d, tips[j]-d):
                if 1 <= v <= m and not used[v]:
                    used[v] = True; old = tips[j]; tips[j] = v; cnt[j] += 1; paths[j].append(v)
                    if rec(d-1): return True
                    used[v] = False; tips[j] = old; cnt[j] -= 1; paths[j].pop()
        return False
    return [list(p) for p in paths] if rec(m) else None
def graceful(paths, top):
    edges = []; verts = [0]
    for p in paths:
        q = [0]+p; edges += list(zip(q, q[1:])); verts += p
    for inner, outer in top:
        edges += [(0, inner), (inner, outer)]; verts += [inner, outer]
    N = len(edges)
    return sorted(verts) == list(range(N+1)) and sorted(abs(a-b) for a, b in edges) == list(range(1, N+1))
def parts(m, maxp, lo=1):
    if m == 0: yield []; return
    for a in range(lo, m+1):
        for rest in parts(m-a, a, lo) if False else ():
            pass
    def gen(m, mx):
        if m == 0: yield []; return
        for a in range(min(m, mx), 0, -1):
            for rest in gen(m-a, a): yield [a]+rest
    yield from gen(m, m)
M = int(sys.argv[1]); bases = nodeal = trees = 0
for m in range(1, M+1):
    tops = [frame(m, t, solve(m, t)) for t in range(1, m+2)] + [even.E_legs(m, u) for u in range(0, m+2)] + [r3.R3_legs(m)]
    for legs in parts(m, m):
        d = find_deal(legs)
        if d is None: nodeal += 1; continue
        bases += 1
        for top in tops:
            assert graceful(d, top), (legs, len(top)); trees += 1
print(f"bases: every spider with m <= {M} edges that has a deal: {bases} (no deal: {nodeal}); stacked with every explicit block: {trees} trees, all graceful from the definition")
