"""Theorem A: every tree to 14 nodes; every growing order for n <= 9; big random trees and k-distant trees."""
import sys, math, random
from common import *

def check(par, w=None):
    n = len(par); col, P, Q, x = numbering(par); N = longer(par, x); c = cuts(par)
    assert sorted(x) == list(range(n))
    W = max(c[1:]); worst = 0
    for K in range(1, n):
        e = N[n - 1 - K] - K
        assert 0 <= e <= c[K] - 1, (par, K, e, c[K])
        worst = max(worst, e)
    L = sorted(abs(x[i] - x[par[i]]) for i in range(1, n))
    for k, l in enumerate(L, 1): assert k <= l <= min(n - 1, k + W - 1)
    return W, worst

def canon(nb, r, p):
    return "(" + "".join(sorted(canon(nb, v, r) for v in nb[r] if v != p)) + ")"
def key(nb): return min(canon(nb, r, -1) for r in range(len(nb)))
def trees(nmax):
    cur = [[[]]]
    for n in range(2, nmax + 1):
        seen = {}
        for nb in cur:
            for u in range(n - 1):
                nb2 = [list(a) for a in nb] + [[u]]; nb2[u].append(n - 1)
                seen.setdefault(key(nb2), nb2)
        cur = list(seen.values()); yield n, cur

def all_orders(nb):
    n = len(nb)
    def rec(par, name, front):
        if len(par) == n: yield list(par); return
        for k, (u, v) in enumerate(front):
            name[v] = len(par); par.append(name[u])
            yield from rec(par, name, front[:k] + front[k+1:] + [(v, z) for z in nb[v] if z != u])
            par.pop()
    for r in range(n): yield from rec([-1], {r: 0}, [(r, v) for v in nb[r]])

def bound(n, D): return 1 if D <= 2 else (D - 2) * math.log(n) / math.log(D - 1) + 1

if __name__ == "__main__":
    rng = random.Random(3); nmax = int(sys.argv[1]); nall = int(sys.argv[2])
    for n, T in trees(nmax):
        orders = 0
        for nb in T:
            D = max(map(len, nb))
            for r in range(n):
                p = depth_first(nb, r); W, e = check(p); orders += 1
                if len(nb[r]) == 1: assert W <= bound(n, D) + 1e-9
                for _ in range(3): check(random_growing(nb, r, rng)); orders += 1
            if n <= nall:
                for p in all_orders(nb): check(p); orders += 1
        print(f"n={n}: {len(T)} trees, {orders} orders, all hold", flush=True)
    # big random trees, degree at most D
    for n in (1000, 10000, 100000):
        for D in (3, 4, 6, 10):
            nb = [[] for _ in range(n)]; op = [0]
            for i in range(1, n):
                k = rng.randrange(len(op)); u = op[k]; nb[u].append(i); nb[i].append(u)
                if len(nb[u]) == D: op[k] = op[-1]; op.pop()
                op.append(i)
            r = next(u for u in range(n) if len(nb[u]) == 1)
            W, e = check(depth_first(nb, r)); assert W <= bound(n, D)
            W2, e2 = check(random_growing(nb, r, rng))
            print(f"random n={n} D={D}: depth-first w={W} (bound {bound(n,D):.1f}) largest error {e}; random growing order w={W2}, error {e2}", flush=True)
    # k-distant trees with full branches: w <= k(D-2)+1, error <= (k-1)(D-2)
    for k in (1, 2, 3, 4):
        for D in (3, 4, 5):
            for dens in (1.0, 0.6):
                par = [-1]; 
                def grow(u, d):
                    if d == 0: return
                    ch = sum(rng.random() < dens for _ in range(D - 1))
                    for _ in range(ch): par.append(u); grow(len(par) - 1, d - 1)
                s = 0; par.append(0); s = 1
                while len(par) < 20000:
                    for _ in range(D - 2):
                        if rng.random() < dens: par.append(s); grow(len(par) - 1, k - 1)
                    par.append(s); s = len(par) - 1
                W, e = check(par)
                assert W <= k * (D - 2) + 1 and e <= (k - 1) * (D - 2), (k, D, W, e)
                print(f"{k}-distant D={D} density {dens}: w={W} (bound {k*(D-2)+1}), largest error {e} (bound {(k-1)*(D-2)})")
