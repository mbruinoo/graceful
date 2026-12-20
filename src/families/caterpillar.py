"""Explicit L-only chain for every caterpillar (and so every star and path), all inserts at an END slot.
Caterpillar given by spine degrees d_1..d_r (r >= 1, every d_i >= 2), spine s_1..s_r, s_i has d_i - 2 leaves
(d_1 - 1 and d_r - 1 at the ends; for r = 1 a star K_{1,d}).
Chain: start line [s_1, y]; then runs R_1..R_r, run R_i has k_i = d_i - 1 moves.
Odd runs put the new vertex at the TOP slot and hang it on the vertex at slot 0;
even runs put the new vertex at slot 0 and hang it on the vertex at the top slot.
The last vertex of run R_i is s_{i+1}.
Usage: python3 caterpillar.py N  (all caterpillars with spine degree sequences summing to at most N vertices, + random big ones)"""
import sys, random
from check import check_chain, replay_text
def chain(ds):
    nxt = [2]; edges = []
    def new(): v = nxt[0]; nxt[0] += 1; return v
    s, y = 0, 1; edges.append((0, 1)); line = [0, 1]; steps = []
    for i, d in enumerate(ds):
        for j in range(d - 1):
            v = new(); m = len(line) + 0
            if i % 2 == 0: p = line[0]; slot = m
            else: p = line[-1]; slot = 0
            edges.append((p, v)); steps.append([(v, slot)]); line.insert(slot, v)
    return edges, [0, 1], steps
def is_caterpillar_with(edges, ds):
    nb = {}
    for u, v in edges: nb.setdefault(u, set()).add(v); nb.setdefault(v, set()).add(u)
    inner = [v for v in nb if len(nb[v]) > 1]
    if len(ds) == 1: return len(inner) == 1 and len(nb[inner[0]]) == ds[0]
    ends = [v for v in inner if sum(u in inner for u in nb[v]) == 1]
    if len(ends) != 2: return False
    # walk the spine from each end, compare degree sequences
    for e in ends:
        seq, prev, cur = [], None, e
        while cur is not None:
            seq.append(len(nb[cur])); nx = [u for u in nb[cur] if u in inner and u != prev]
            prev, cur = cur, (nx[0] if nx else None)
        if seq == list(ds): return True
    return False
if __name__ == "__main__":
    N = int(sys.argv[1]); cnt = 0
    def comps(total, first=True):
        if total == 0: yield []; return
        for d in range(2, total + 2):
            if d - 1 <= total:
                for rest in comps(total - (d - 1)): yield [d] + rest
    for n in range(3, N + 1):
        for ds in comps(n - 2):  # sum (d_i - 1) = n - 2
            if len(ds) == 0: continue
            e, st, steps = chain(ds); check_chain(e, st, steps)
            assert len(e) + 1 == n and is_caterpillar_with(e, ds), ds; cnt += 1
    random.seed(1)
    for _ in range(200):
        ds = [random.randint(2, 6) for _ in range(random.randint(1, 60))]
        e, st, steps = chain(ds); check_chain(e, st, steps); assert is_caterpillar_with(e, ds); cnt += 1
    for n in (50, 100, 200):
        e, st, steps = chain([2] * (n - 2)); check_chain(e, st, steps); cnt += 1   # path P_n
        e, st, steps = chain([n - 1]); check_chain(e, st, steps); cnt += 1          # star K_{1,n-1}
    print("caterpillar chains checked:", cnt)
    open("caterpillar.chain", "w").write('\n'.join(replay_text("cat%d" % i, *chain(ds)) for i, ds in
        enumerate([[2] * 8, [5], [3, 2, 4], [2, 5, 2, 3, 2]])) + '\n')
