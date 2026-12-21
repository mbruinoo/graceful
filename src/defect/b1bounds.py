"""B1: the trivial upper bounds on def(T) from known graceful classes, on uniform random trees.
def(T) <= |T| - |S| for any subtree S that is known graceful (delete the other dots leaf by leaf, +1 each).
Classes used: caterpillars (Rosa 1967; largest caterpillar subtree = max over paths P of sum_{v in P}(deg v - 1) + 2),
diameter <= 5 (Hrncar-Haviar 2001; largest = max over edges uv of the dots within distance 2 of u or v),
any tree on <= 35 dots (Fang 2010).   python3 b1bounds.py N SAMPLES SEED"""
import sys, random
from collections import deque

def random_tree(n, rng):
    if n == 2: return [[1], [0]]
    pr = [rng.randrange(n) for _ in range(n - 2)]
    deg = [1] * n
    for x in pr: deg[x] += 1
    adj = [[] for _ in range(n)]
    import heapq
    leaves = [i for i in range(n) if deg[i] == 1]; heapq.heapify(leaves)
    for x in pr:
        l = heapq.heappop(leaves); adj[l].append(x); adj[x].append(l)
        deg[x] -= 1
        if deg[x] == 1: heapq.heappush(leaves, x)
    a, b = heapq.heappop(leaves), heapq.heappop(leaves); adj[a].append(b); adj[b].append(a)
    return adj

def max_caterpillar(adj):
    n = len(adj); w = [len(a) - 1 for a in adj]
    # max weight path (vertex weights w >= 0), tree DP
    order, par = [0], [-1] * n; par[0] = 0
    for v in order:
        for u in adj[v]:
            if par[u] == -1 and u != 0: par[u] = v; order.append(u)
    down = [0] * n; best = 0
    for v in reversed(order):
        top = [0, 0]
        for u in adj[v]:
            if u != par[v] or v == 0 and False:
                pass
        ch = sorted((down[u] for u in adj[v] if par[u] == v and u != v), reverse=True)
        down[v] = w[v] + (ch[0] if ch else 0)
        best = max(best, w[v] + sum(ch[:2]))
    return min(n, best + 2)

def ball2(adj, srcs):
    seen = set(srcs); q = deque((s, 0) for s in srcs)
    while q:
        v, d = q.popleft()
        if d == 2: continue
        for u in adj[v]:
            if u not in seen: seen.add(u); q.append((u, d + 1))
    return len(seen)

def max_diam5(adj):
    return max(ball2(adj, [u, v]) for u in range(len(adj)) for v in adj[u] if u < v)

N, S, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(seed)
cat = []; d5 = []
for _ in range(S):
    adj = random_tree(N, rng)
    cat.append(N - max_caterpillar(adj)); d5.append(N - max_diam5(adj))
best = [min(a, b, max(0, N - 35)) for a, b in zip(cat, d5)]
f = lambda xs: f"mean {sum(xs)/len(xs):.1f}, min {min(xs)}, max {max(xs)}"
print(f"N={N}, {S} uniform random trees: bound from caterpillars {f(cat)}; from diameter <= 5 {f(d5)}; "
      f"best of these and Fang (N-35) {f(best)}; as a share of N {sum(best)/len(best)/N:.2f}")
