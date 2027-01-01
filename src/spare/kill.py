# families meant to break the statement, as input lines for spare.cpp.  python3 kill.py {dclass|paths|stars|cats|random}
import sys, random

def line(tag, adj, v, bs=None):
    order, par, idx = [v], [], {v: 0}
    stack = [(v, None)]
    def kids(x, p):
        return [y for y in adj[x] if y != p]
    st = [(c, v) for c in reversed(kids(v, None))]
    while st:
        x, p = st.pop()
        idx[x] = len(order); order.append(x); par.append(idx[p])
        st += [(c, x) for c in reversed(kids(x, p))]
    m = len(par)
    for b in (bs or [None]):
        lo, hi = (1, m+1) if b is None else (b, b)
        print(tag, m, *par, lo, hi)

def tree(edges):
    adj = {0: []}
    for x, y in edges:
        adj.setdefault(x, []).append(y); adj.setdefault(y, []).append(x)
    return adj

def dclass(a, b, L, extra=None):
    """w joined to two star centres with a and b leaves; a path of L edges at w; returns adj, w, end, marks"""
    E, n = [], [0]
    def new(p):
        n[0] += 1; E.append((p, n[0])); return n[0]
    c1, c2 = new(0), new(0)
    l1 = [new(c1) for _ in range(a)]; l2 = [new(c2) for _ in range(b)]
    e = 0; path = [0]
    for _ in range(L): e = new(e); path.append(e)
    if extra is not None:
        at = {"w": 0, "c1": c1, "c2": c2, "end": e, "leaf": l1[0] if l1 else c1, "mid": path[len(path)//2]}[extra]
        new(at)
    return tree(E), 0, e

def divisor_ok(a, b):
    m = a+b+2
    for d in range(1, m//2+1):
        if m % d: continue
        for j in range(d):
            if d % 2 and j % 2: continue
            if a == m//d-2+j or b == m//d-2+j: return True
    return False

def path(n): return tree([(i, i+1) for i in range(n-1)])

def main(what):
    rng = random.Random(5)
    if what == "dclass":
        for a in range(1, 31):
            for b in range(1, a+1):
                if divisor_ok(a, b): continue                  # only the trees where 0 cannot go on v
                if a+b > 40: continue
                for L in (0, 1, 2, 3, 6):
                    for ex in (None, "w", "c1", "c2", "end", "leaf"):
                        if a+b > 20 and ex not in (None, "w"): continue
                        adj, w, e = dclass(a, b, L, ex)
                        line(f"D({a},{b},{L})+{ex}", adj, e)
                for (x, y) in ((a-1, b), (a, b-1)):            # one leaf less
                    if x >= 1 and y >= 1 and a+b <= 20:
                        adj, w, e = dclass(x, y, 2)
                        line(f"D({a},{b})-leaf({x},{y},2)", adj, e)
    if what == "paths":
        for n in (50, 51, 52, 53, 100, 101, 150, 201):
            m = n-1
            vs = sorted({1, 2, 3, 7, m//4, m//3, m//2-2, m//2-1, m//2})
            bs = None if n <= 101 else sorted({1, 2, 3, 4, 5, 6, 7, 10, 20, n//3, n//2, n//2+1, n-2, n-1, n})
            for v in vs:
                line(f"path{n}.v{v}", path(n), v, bs)
    if what == "paths_small":
        for n in range(3, 46):
            for v in range((n+1)//2):
                line(f"path{n}.v{v}", path(n), v)
    if what == "stars":
        for k in range(2, 9):
            for s in range(1, 13):
                if k*(s+1) > 70: continue
                E, n, c, l = [], 0, [], []
                for i in range(k):
                    n += 1; E.append((0, n)); cc = n; c.append(cc)
                    for j in range(s): n += 1; E.append((cc, n))
                    l.append(n)
                for tag, v in (("mid", 0), ("centre", c[0]), ("leaf", l[0])):
                    line(f"stars{k}x{s}.{tag}", tree(E), v)
    if what == "cats":
        for t in range(150):
            s = rng.randrange(5, 30); E = [(i, i+1) for i in range(s-1)]; n = s
            p = rng.choice([0.2, 0.5, 1.5, 4])
            for i in range(1, s-1):
                for _ in range(int(rng.expovariate(1/p))):
                    if n < 90: E.append((i, n)); n += 1
            v = rng.randrange(n)
            line(f"cat{t}.n{n}.v{v}", tree(E), v)
    if what == "random":
        for t in range(300):
            n = rng.choice([20, 30, 40, 60])
            kind = t % 3
            E = [(rng.randrange(i) if kind == 0 else rng.randrange(max(0, i-3), i) if kind == 1
                  else rng.randrange(max(1, i//4)), i) for i in range(1, n)]
            v = rng.randrange(n)
            line(f"rand{t}.n{n}.k{kind}.v{v}", tree(E), v)

main(sys.argv[1])
