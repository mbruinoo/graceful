# the survivors on larger trees, with a SAT solver. python3 big.py n seconds seed
import sys, time, random
from pysat.solvers import Solver
import common as c

def flat(par):
    """parent list (nodes 1..m, parent smaller) to nested tuple"""
    kids = [[] for _ in range(len(par) + 1)]
    for i, p in enumerate(par, 1): kids[p].append(i)
    def rec(x): return tuple(sorted(rec(y) for y in kids[x]))
    return rec(0)

class Lab:
    def __init__(s, t):
        par, tw = c.parents(t); m = len(par); N = m + 1
        s.m, s.N = m, N
        X = lambda i, l: (i-1)*N + l                    # node i (1..m) has number l
        Y = lambda i, d: m*N + (i-1)*N + d              # edge above i has length d
        s.X, s.Y = X, Y
        top = [2*m*N]
        cl = []
        def amo(v):                                     # at most one (sequential counter)
            prev = None
            for x in v:
                top[0] += 1; q = top[0]
                cl.append([-x, q])
                if prev: cl.append([-prev, q]); cl.append([-prev, -x])
                prev = q
        for i in range(1, m+1):
            cl.append([X(i,l) for l in range(1,N+1)]); amo([X(i,l) for l in range(1,N+1)])
            cl.append([Y(i,d) for d in range(1,N+1)])
        for l in range(1, N+1):
            amo([X(i,l) for i in range(1,m+1)]); amo([Y(i,d) for i, d in ((i, l) for i in range(1,m+1))])
        for i in range(1, m+1):
            p = par[i-1]
            for l in range(1, N+1):
                if p == 0: cl.append([-X(i,l), Y(i,l)]); continue
                for k in range(1, N+1):
                    if k != l: cl.append([-X(i,l), -X(p,k), Y(i,abs(k-l))])
        for i in range(1, m+1):                          # a length forces where the two ends can be
            p = par[i-1]
            for d in range(1, N+1):
                if p == 0: cl.append([-Y(i,d), X(i,d)]); continue
                for k in range(1, N+1):
                    cl.append([-Y(i,d), -X(p,k)] + [X(i,j) for j in (k-d, k+d) if 1 <= j <= N])
                    cl.append([-Y(i,d), -X(i,k)] + [X(p,j) for j in (k-d, k+d) if 1 <= j <= N])
        for var in (X, Y):                               # all values but one are used
            free = []
            for l in range(1, N+1):
                top[0] += 1; q = top[0]; free.append(q)
                cl.append([q] + [var(i,l) for i in range(1, m+1)])
            amo(free)
        for i in range(1, m+1):                          # identical siblings in increasing order
            j = tw[i-1]
            if j:
                for l in range(1, N+1):
                    for k in range(1, l+1): cl.append([-X(j,l), -X(i,k)])
        s.par = par
        s.sol = Solver(name="glucose4", bootstrap_with=cl)
        s.found = set()
    def ask(s, a=None, b=None, secs=20):
        """True / False / None (gave up): is there a labelling leaving number a and length b free?"""
        for fa, fb in s.found:
            if (a is None or a == fa) and (b is None or b == fb): return True
        A = []
        if a: A += [-s.X(i,a) for i in range(1,s.m+1)]
        if b: A += [-s.Y(i,b) for i in range(1,s.m+1)]
        import threading
        tm = threading.Timer(secs, s.sol.interrupt); tm.start()
        r = s.sol.solve_limited(assumptions=A, expect_interrupt=True); tm.cancel(); s.sol.clear_interrupt()
        if r:
            M = s.sol.get_model(); f = [0]*(s.m+1)
            for i in range(1, s.m+1): f[i] = next(l for l in range(1,s.N+1) if M[s.X(i,l)-1] > 0)
            d = [abs(f[i]-f[s.par[i-1]]) for i in range(1, s.m+1)]
            assert len(set(f)) == s.m+1 and len(set(d)) == s.m and max(f) <= s.N and max(d) <= s.N
            fa = (set(range(1,s.N+1)) - set(f)).pop(); fb = (set(range(1,s.N+1)) - set(d)).pop()
            assert (a in (None, fa)) and (b in (None, fb))
            s.found.add((fa, fb))
        return r

def families(n, rng):
    m = n - 1
    yield "star", tuple([()]*m)
    yield "path from end", flat(list(range(m)))
    yield "spider, legs of 2", flat([0 if i % 2 else i-1 for i in range(1, m+1)])
    yield "one child, then a star", flat([0] + [1]*(m-1))
    yield "two children, then a star, then stars", flat([0, 1] + [2]*(m-2))
    yield "complete binary", flat([(i-1)//2 for i in range(1, m+1)])
    # v with two stars below (where graceful with v on 0 first fails)
    h = (m-2)//2
    yield "two stars under v", flat([0, 0] + [1]*h + [2]*(m-2-h))
    for k in range(6):
        yield f"random {k}", flat([rng.randrange(i) for i in range(1, m+1)])
    for k in range(3):                                    # all nodes but v of odd degree
        par = []
        par += [0]
        while len(par) + 2 <= m:
            x = rng.randrange(1, len(par)+1); par += [x, x]
        while len(par) < m: par.append(0)
        yield f"odd degrees {k}", flat(par)

if __name__ == "__main__":
    n, budget, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(seed); t0 = time.time()
    for nm, t in families(n, rng):
        if time.time() - t0 > budget: print("out of time before", nm); break
        L = Lab(t); N = L.N; t1 = time.time()
        cols = {b: L.ask(b=b) for b in range(1, N+1)}
        diag = []
        for b in range(1, N+1):
            r = L.ask(a=b, b=b, secs=5)
            if r: diag.append(b); break
        a1 = L.ask(a=1); NN = L.ask(a=N, b=N, secs=5)
        print(f"n={n} {nm:38s} columns yes {sum(v is True for v in cols.values())}/{N} "
              f"no {[b for b,v in cols.items() if v is False]} open {[b for b,v in cols.items() if v is None]} | "
              f"some (b,b): {'yes b=%d' % diag[0] if diag else 'none found'} | a=1: {a1} | (N,N): {NN} [{time.time()-t1:.1f}s]", flush=True)
