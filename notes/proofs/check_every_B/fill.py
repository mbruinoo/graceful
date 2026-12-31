"""The numbering of notes/proofs/every_tree_B_31dec.md, written from that text (not from src/blurred/every.py).
A tree is a parent list: par[0] = -1, par[v] < v.  python3 fill.py  runs all checks; python3 fill.py big  adds n = 10^6."""
import math, random, sys

def best_h(n):                      # least h with 5h^2 >= 2n
    h = max(1, math.isqrt(2*n//5))
    while 5*h*h < 2*n: h += 1
    return h

def cut(par, h):
    n = len(par); left = [1]*n; inS = [False]*n
    for v in range(n-1, -1, -1):
        if left[v] > h: inS[v] = True
        elif v: left[par[v]] += left[v]
    if not any(inS): inS[0] = True  # only when n <= h
    return inS

def pieces(par, inS):
    """list of (nodes of r's colour, other nodes, r, s) with rs the chosen edge to S"""
    n = len(par); depth = [0]*n; comp = [-1]*n; P = []; r = []
    for v in range(1, n): depth[v] = depth[par[v]] + 1
    for v in range(n):
        if inS[v]: continue
        if v == 0 or inS[par[v]]:
            comp[v] = len(P); P.append([]); r.append((v, par[v]) if v else None)
        else: comp[v] = comp[par[v]]
        P[comp[v]].append(v)
    for v in range(1, n):
        if inS[v] and not inS[par[v]] and r[comp[par[v]]] is None: r[comp[par[v]]] = (par[v], v)
    out = []
    for nodes, (x, s) in zip(P, r):
        c = depth[x] & 1
        out.append(([v for v in nodes if depth[v] & 1 == c], [v for v in nodes if depth[v] & 1 != c], x, s))
    return out

def fill(par, h, order="steady", balance=True, check=True):
    n = len(par); inS = cut(par, h); S = [v for v in range(n) if inS[v]]; sig = len(S)
    C = pieces(par, inS); k = len(C); M = n - sig
    size = lambda c: len(c[0]) + len(c[1])
    if order == "steady":           # running total stays near i*m (all compared as integers, times k)
        big = [c for c in C if size(c)*k >= M]; small = [c for c in C if size(c)*k < M]; seq = []; tot = 0
        for i in range(k):
            c = (big if tot*k <= i*M else small).pop(); seq.append(c); tot += size(c)
            if check: assert k - M <= tot*k - (i+1)*M <= h*k - M
    else: seq = sorted(C, key=size, reverse=True)
    x = [None]*n
    for i, v in enumerate(S): x[v] = i
    L = R = 0; where = []
    def put(c, r_left):             # one colour on the next free numbers at the left end, the other at the right end
        nonlocal L, R
        a, b = (c[0], c[1]) if r_left else (c[1], c[0]); L0, R0 = L, R
        for v in a: x[v] = sig + L; L += 1
        for v in b: x[v] = n-1-R; R += 1
        where.append((c, r_left, L0, R0, L, R))
    for j in range(k//2):
        a, b = seq[2*j], seq[2*j+1]
        d = (len(a[0])-len(a[1])) - (len(b[0])-len(b[1]))
        first = d*(L-R) <= 0 if balance else True
        put(a, first); put(b, not first)
        if check: assert abs(L-R) <= 2*h
    if k % 2: put(seq[-1], True)
    assert sorted(x) == list(range(n))
    if check:
        assert sig*(h+1) <= n or n <= h
        for c, r_left, L0, R0, L1, R1 in where:
            assert 1 <= size(c) <= h
            l = abs(x[c[2]] - x[c[3]])
            if r_left: assert L0+1 <= l <= sig+L1-1
            else: assert M-R1+1 <= l <= M+sig-1-R0
            mem = set(c[0]) | set(c[1])
            for v in mem:
                if par[v] in mem: assert M-(L1+R1)+1 <= abs(x[v]-x[par[v]]) <= M-1-(L0+R0)
    return x, sig

def errors(par, x):                 # min and max over t of (edges longer than t) - (n-1-t)
    n = len(par); c = [0]*n
    for v in range(1, n): c[abs(x[v]-x[par[v]])] += 1
    e = lo = hi = 0                 # t = n-1: 0
    for t in range(n-2, -1, -1):
        e += c[t+1] - 1; lo = min(lo, e); hi = max(hi, e)
    return lo, hi

def test(par, h):
    x, sig = fill(par, h); lo, hi = errors(par, x)
    assert 2*hi <= 5*h + 2*sig + 1 and -2*lo <= 3*h + 2*sig + 1, (par, h, lo, hi)
    return lo, hi, sig

def rooted(n):                      # Beyer-Hedetniemi: every rooted tree once, as a level sequence
    L = list(range(n))
    while True:
        last = [0]*n; par = [-1]*n
        for i in range(1, n): par[i] = last[L[i]-1]; last[L[i]] = i
        yield par
        p = n-1
        while p > 0 and L[p] == 1: p -= 1
        if p <= 0: return
        q = p-1
        while L[q] != L[p]-1: q -= 1
        for i in range(p, n): L[i] = L[i-(p-q)]

def hang(shapes):                   # one centre, the given branches (parent lists)
    par = [-1]
    for s in shapes:
        b = len(par); par += [0 if p < 0 else b+p for p in s]
    return par
star = lambda m: [-1]+[0]*(m-1)
path = lambda m: list(range(-1, m-1))
broom = lambda m: [-1, 0]+[1]*(m-2)

def families(n, rnd):
    q = math.isqrt(n); h = best_h(n)
    yield "path", path(n)
    yield "star", star(n)
    yield "binary", [-1]+[(v-1)//2 for v in range(1, n)]
    yield "random attachment", [-1]+[rnd.randrange(v) for v in range(1, n)]
    yield "legs of 2", hang([path(2)]*((n-1)//2))
    pa = [-1, 0]; ends = [0, 1]
    for v in range(2, n): p = rnd.choice(ends); pa.append(p); ends += [p, v]
    yield "preferential", pa
    yield "star of stars", hang([star(q)]*((n-1)//q))
    yield "stars of h, two colourings", hang([star(h) if i % 2 else broom(h) for i in range((n-1)//h)])
    yield "half leaves, half stars of h", hang([[-1]]*(n//2) + [star(h) if i % 2 else broom(h) for i in range(n//2//h)])
    yield "all stars of h but few", hang([[-1]]*(n-1-h*10) + [star(h) if i % 2 else broom(h) for i in range(10)])
    yield "random branches", hang([[-1]+[rnd.randrange(v) for v in range(1, rnd.randint(1, 2*h))] for _ in range(n//h)])

if __name__ == "__main__":
    cnt = runs = 0
    for n in range(2, 14):
        for par in rooted(n):
            cnt += 1
            for h in range(1, n): test(par, h); runs += 1
            lo, hi, _ = test(par, best_h(n)); assert max(-lo, hi)**2 <= 16*n
    print(f"every rooted tree, 2..13 nodes ({cnt}), every h: {runs} numberings, all bounds hold")
    rnd = random.Random(1); worst = {}
    for n in [50, 200, 1000, 10000, 100000] + ([1000000] if "big" in sys.argv else []):
        for name, par in families(n, rnd):
            N = len(par); h = best_h(N); lo, hi, sig = test(par, h); assert max(-lo, hi)**2 <= 16*N
            print(f"n={N:8d} {name:30s} h={h:4d} cut nodes={sig:5d} e from {lo:6d} to {hi:5d}  largest/sqrt(n)={max(-lo,hi)/math.sqrt(N):.2f}")
            if N <= 1100:
                for h2 in range(1, N, max(1, N//40)): test(par, h2)
    print("controls (a step left out; the proved bound should break):")
    n = 100000; h = best_h(n)
    a = [hang([star(h)]*((n-1)//h)), hang([[-1]]*(n//2)+[star(h)]*(n//2//h))]
    for name, par, kw in (("largest pieces first", a[1], dict(order="size")), ("no left/right choice", hang([star(4), broom(4)]*((n-1)//8)), dict(balance=False))):
        x, sig = fill(par, h, check=False, **kw); lo, hi = errors(par, x)
        print(f"  {name}: e from {lo} to {hi}, bound {2.5*h+sig+.5}: {'breaks' if hi > 2.5*h+sig+.5 or -lo > 1.5*h+sig+.5 else 'does not break here'}")
    print("ALL PASSED")
