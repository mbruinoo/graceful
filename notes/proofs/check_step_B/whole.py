"""6. The proof's plan on real trees far below the theorem's size: random numbers off I meeting the congruence, then changes on I only.
Differences mod k, and sums in a group (section 9). Control: with the congruence broken, I alone must never succeed.
The proof speaks of a typical draw on a large tree, so the pass test is at about 2000 nodes; at 200 nodes a single draw often misses."""
from common import *
import sys, time
rng = random.Random(5); ok = True
def say(name, good):
    global ok; ok &= good; print(("pass  " if good else "FAIL  ")+name)
def setI(par, k):
    n = len(par); nb = [[] for _ in par]
    for v in range(1, n): nb[v].append(par[v]); nb[par[v]].append(v)
    s = [1]*n
    for v in range(1, n): s[v] = -s[par[v]]
    L = [v for v in range(n) if len(nb[v]) == 1]
    if any(sum(len(nb[w]) == 1 for w in nb[u]) >= k for u in range(n)): return None
    if len(L) >= n/8: C = L; d = 1
    else:
        C = []; used = set(); d = 2
        for u in range(n):
            if len(nb[u]) == 2 and all(len(nb[w]) == 2 for w in nb[u]) and not used & {u, *nb[u]}: C.append(u); used |= {u, *nb[u]}
    P = [u for u in C if s[u] == 1]; Q = [u for u in C if s[u] == -1]
    if len(Q) > len(P): P = Q; s = [-a for a in s]
    assert 40*len(P) >= n
    return nb, s, P, d
def run(par, k, add, neg, elts, sums, good, steps=60000):
    """elts 0..k-1 with table add; returns True if tau reached by changing I only."""
    nb, s, I, d = setI(par, k); n = len(par); m = n-1; Is = set(I); R = [u for u in range(n) if u not in Is]
    def el(a, b, sa): return add[a][b] if sums else (add[a][neg[b]] if sa > 0 else add[b][neg[a]])
    T = [0]*(2*k)
    if not sums:
        for i in range(n): T[i % k] += 1
        for i in range(1, n): T[k+i % k] += 1
    else:   # section 9: node remainder class set contains 0; for d=1 edges omit 0 from it; otherwise any balanced choice
        b = n % k
        for e in range(k): T[e] = n//k+(e < b)
        for e in range(k): T[k+e] = (n//k+(0 < e < b)) if b else n//k-(e == 0)
    def times(c, a):
        r = 0; a = a if c >= 0 else neg[a]
        for _ in range(abs(c)): r = add[r][a]
        return r
    def tot(f):
        r = 0
        for a in f: r = add[r][a]
        return r
    sig = lambda o: tot(times(T[o+e], e) for e in range(k))
    want = add[sig(k)][neg[times(d, sig(0))]]
    while True:
        x = [rng.randrange(k) for _ in par]
        lhs = tot(times((1 if sums else s[u])*len(nb[u])-d, x[u]) for u in R)
        if (lhs == want) == good: break
    V = [-t for t in T]
    for v in range(n):
        V[x[v]] += 1
        if v: V[k+el(x[v], x[par[v]], s[v])] += 1
    E = sum(a*a for a in V)
    for it in range(steps):
        if E == 0: return True
        u = rng.choice(I); y = rng.randrange(k); old = x[u]
        ch = [(old, -1), (y, 1)]+[(k+el(old, x[w], 1), -1) for w in nb[u]]+[(k+el(y, x[w], 1), 1) for w in nb[u]]
        e = E
        for c, a in ch: e += 2*a*V[c]+1; V[c] += a
        if e <= E or rng.random() < math.exp((E-e)/1.5): E = e; x[u] = y
        else:
            for c, a in ch: V[c] -= a
    return E == 0
def cyc(k): return [[(a+b) % k for b in range(k)] for a in range(k)], [-a % k for a in range(k)]
xor = [[a ^ b for b in range(4)] for a in range(4)], [0, 1, 2, 3]
def trim(par, k):
    """drop leaves until every node has fewer than k; relabel."""
    while True:
        n = len(par); deg = [0]*n
        for v in range(1, n): deg[v] += 1; deg[par[v]] += 1
        seen = {}; drop = set()
        for v in range(1, n):
            if deg[v] == 1:
                seen[par[v]] = seen.get(par[v], 0)+1
                if seen[par[v]] >= k-1: drop.add(v)     # k-2 kept, so node 0 may be a leaf too
        if not drop: return par
        new = {}; out = []
        for v in range(n):
            if v not in drop: new[v] = len(out); out.append(-1 if v == 0 else new[par[v]])
        par = out
def trees(k, n):
    return [[-1]+list(range(n-1))]+[trim(random_tree(n, rng, mode), k) for mode in (0, 1, 2)]
for name, k, G, sums in (("differences mod 3", 3, cyc(3), 0), ("differences mod 4", 4, cyc(4), 0), ("differences mod 5", 5, cyc(5), 0),
                         ("sums mod 4", 4, cyc(4), 1), ("sums in Z2 x Z2", 4, xor, 1)):
    small = [t for _ in range(4) for t in trees(k, 200)]
    print(f"  {name}: about 200 nodes, first random draw off I enough on {sum(run(t, k, *G, None, sums, True, 30000) for t in small)} of {len(small)} trees (information only)")
    ts = [t for _ in range(3) for t in trees(k, 2000)]
    a = sum(run(t, k, *G, None, sums, True) for t in ts)
    say(f"{name}: {min(map(len, ts))} to 2000 nodes, counts reached at the first draw on {a} of {len(ts)} trees", a == len(ts))
    def can_break(t):
        nb, s, I, d = setI(t, k); Is = set(I); g = k if G is not xor else 2
        for u in range(len(t)):
            if u not in Is: g = math.gcd(g, (1 if sums else s[u])*len(nb[u])-d)
        return g > 0 and (g == 1 or g < k and G is not xor)
    tc = [t for t in ts if can_break(t)][:4]
    c = sum(run(t, k, *G, None, sums, False, 20000) for t in tc)
    say(f"  control: congruence broken, must never be reached ({c} of {len(tc)})", c == 0 and len(tc) > 0)
sys.exit(not ok)
