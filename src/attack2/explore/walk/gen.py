# Random leafy trees with a prescribed skeleton shape.  Vertices 0..k-1 are the skeleton (inner vertices),
# k.. are leaves.  Leaf counts: 'comp' = uniform random composition of N-k into k positive parts (the
# large2 convention), or a callable giving each skeleton vertex its leaf count.
import random

def composition(total, parts, R):
    cuts = sorted(R.sample(range(1, total), parts - 1))
    b = [0] + cuts + [total]
    return [b[i + 1] - b[i] for i in range(parts)]

def prufer(k, R):
    if k == 1: return []
    if k == 2: return [(0, 1)]
    import heapq
    P = [R.randrange(k) for _ in range(k - 2)]
    deg = [1] * k
    for x in P: deg[x] += 1
    leaves = [v for v in range(k) if deg[v] == 1]; heapq.heapify(leaves); E = []
    for x in P:
        v = heapq.heappop(leaves); E.append((v, x)); deg[x] -= 1
        if deg[x] == 1: heapq.heappush(leaves, x)
    E.append((heapq.heappop(leaves), heapq.heappop(leaves)))
    return E

def lobster_skel(k, R):
    """caterpillar skeleton: spine 0..s-1, the other k-s vertices pendant at random spine vertices."""
    s = R.randint(2, k)
    E = [(i, i + 1) for i in range(s - 1)]
    for v in range(s, k): E.append((R.randrange(s), v))
    return E, f's{s}'

def spider_skel(k, R):
    """centre 0, legs = composition of k-1 into j parts, j uniform in 3..min(8,k-1)."""
    j = R.randint(3, max(3, min(8, k - 1)))
    lens = composition(k - 1, j, R); E = []; nxt = 1
    for L in lens:
        prev = 0
        for _ in range(L): E.append((prev, nxt)); prev = nxt; nxt += 1
    return E, 'legs' + '.'.join(map(str, lens))

def general_skel(k, R):
    return prufer(k, R), 'pr'

SKEL = {'lobster': lobster_skel, 'spider': spider_skel, 'general': general_skel}

def leafy(fam, N, R, kmin=2, kmax=None, counts='comp'):
    kmax = kmax or N // 2
    k = R.randint(max(kmin, 4 if fam == 'spider' else 2), kmax)
    E, tag = SKEL[fam](k, R)
    w = composition(N - k, k, R) if counts == 'comp' else [counts(v, R) for v in range(k)]
    nxt = k
    for v in range(k):
        for _ in range(w[v]): E.append((v, nxt)); nxt += 1
    adj = {v: [] for v in range(nxt)}
    for a, b in E: adj[a].append(b); adj[b].append(a)
    return adj, f'{fam}_k{k}_{tag}', w[:k]
