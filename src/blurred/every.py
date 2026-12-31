# The mirrored-pieces numbering for ANY tree; checks one-to-one, the proof's per-edge intervals and |e| <= 22h + 3|S|.
# usage: python3 every.py [nmax]
import math, random, sys
def tree(n, shape, rng):
    par = [-1]*n
    r = int(math.isqrt(n))
    if shape == "path": par[1:] = range(n-1)
    elif shape == "star": par[1:] = [0]*(n-1)
    elif shape == "spider2":
        for i in range(1, n): par[i] = 0 if i % 2 else i-1
    elif shape == "attach":
        for i in range(1, n): par[i] = rng.randrange(i)
    elif shape == "preferential":
        bag = [0]
        for i in range(1, n):
            par[i] = rng.choice(bag); bag += [par[i], i]
    elif shape == "uniform":          # random walk tree (Aldous-Broder): a uniformly random labelled tree
        seen = [None]*n; cur = 0; seen[0] = -1; left = n-1; order = [0]
        while left:
            nx = rng.randrange(n-1); nx += nx >= cur
            if seen[nx] is None: seen[nx] = cur; left -= 1; order.append(nx)
            cur = nx
        idx = {v: i for i, v in enumerate(order)}
        for v in order[1:]: par[idx[v]] = idx[seen[v]]
    elif shape == "starstars":        # sqrt n nodes on a star, each with about sqrt n leaves
        for i in range(1, n): par[i] = 0 if i <= r else 1 + (i % r)
    elif shape == "hubpath":          # a path of sqrt n nodes, each with about sqrt n legs of 2
        for i in range(1, r): par[i] = i-1
        i = r
        while i < n:
            par[i] = rng.randrange(r)
            if i+1 < n: par[i+1] = i
            i += 2
    elif shape == "bigmixed":         # one node of degree about n/10 with random branches
        d = max(1, n//10)
        for i in range(1, n): par[i] = 0 if i <= d else rng.randrange(1, i)
    elif shape == "binary":
        for i in range(1, n): par[i] = (i-1)//2
    return par

def number(par, h):
    n = len(par)
    nb = [[] for _ in range(n)]
    for i in range(1, n): nb[i].append(par[i]); nb[par[i]].append(i)
    size = [1]*n; S = [False]*n
    for u in range(n-1, -1, -1):          # parents come before children
        if size[u] > h: S[u] = True; size[u] = 0
        if u: size[par[u]] += size[u]
    seen = S[:]; pieces = []; attach = set()
    for u in range(n):                    # piece = (colour 0 nodes, colour 1 nodes); colour 0 holds the node next to S
        if S[u]: continue
        if not seen[u] and (u == 0 or S[par[u]]):
            seen[u] = True; attach.add(u); col = [[u], []]; st = [(u, 0)]
            while st:
                v, c = st.pop()
                for w in nb[v]:
                    if not seen[w]: seen[w] = True; col[1-c].append(w); st.append((w, 1-c))
            pieces.append(col)
    assert all(seen)
    # order the pieces so that both colour counts grow evenly (Steinitz; here a greedy choice among the types)
    types = {}
    for pc in pieces: types.setdefault((len(pc[0]), len(pc[1])), []).append(pc)
    k = len(pieces); M = n - sum(S)
    pbar = sum(len(p[0]) for p in pieces)/max(k, 1); qbar = sum(len(p[1]) for p in pieces)/max(k, 1)
    order = []; dp = dq = 0.0; D = 0.0
    while types:
        t = min(types, key=lambda t: (dp+t[0]-pbar)**2 + (dq+t[1]-qbar)**2)
        order.append(types[t].pop()); dp += t[0]-pbar; dq += t[1]-qbar; D = max(D, abs(dp), abs(dq))
        if not types[t]: del types[t]
    x = [None]*n; pos = 0
    for u in range(n):
        if S[u]: x[u] = pos; pos += 1
    for j in range(k):
        for v in order[j][0] + order[k-1-j][1]: x[v] = pos; pos += 1
    # the proof's two intervals, edge by edge (D taken as 2h)
    sigma = sum(S); m = M/max(k, 1); who = {v: i+1 for i, pc in enumerate(order) for v in pc[0] + pc[1]}
    for v in range(1, n):
        u = par[v]; L = abs(x[u]-x[v])
        if not S[u] and not S[v]:
            i = who[v]; assert who[u] == i and abs(L - m*abs(k+1-2*i)) <= 9*h
        else:
            for c, s in ((u, v), (v, u)):
                if not S[c] and S[s] and c in attach:
                    i = who[c]; assert (i-1)*m - 4*h <= L <= i*m + 4*h + sigma
    return x, sigma, D, k

def error(par, x):
    n = len(par); c = [0]*(n+1)
    for i in range(1, n): c[abs(x[i]-x[par[i]])] += 1
    s = m = 0
    for t in range(n-2, -1, -1):
        s += c[t+1]; m = max(m, abs(s - (n-1-t)))
    return m

if __name__ == "__main__":
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
    rng = random.Random(1); n = 1000
    while n <= nmax:
        h = math.ceil(math.sqrt(n)/3)
        for sh in "path star spider2 binary attach preferential uniform starstars hubpath bigmixed".split():
            par = tree(n, sh, rng)
            x, sigma, D, k = number(par, h)
            assert sorted(x) == list(range(n))
            E = error(par, x); B = 22*h + 3*sigma
            assert E <= B and D <= 2*h, (sh, E, B, D, h)
            print(f"n={n:7d} {sh:12s} h={h:3d} |S|={sigma:4d} pieces={k:7d} drift={D:6.1f}  largest |e|={E:5d} = {E/math.sqrt(n):5.2f} sqrt n   bound {B}")
        n *= 10
