"""Checks for EXPONENT_DOWN.md, section 8.   python3 method_floor.py   (seconds)
mu(T) = min over node sets U and h >= 2 of |U| + h + d, d = most children with >= h nodes below them (in T-U, rooted as T) at one node."""
import random, math, itertools
def family(b):
    par = [-1]+list(range(b-1))
    for v in range(b):
        for _ in range(b): c = len(par); par.append(v); par += [c]*b
    order = sorted(range(len(par)), key=lambda v: 0 if v < b else 1 if par[v] < b else 2); new = {v: i for i, v in enumerate(order)}
    return [-1 if par[v] < 0 else new[par[v]] for v in order]
def heavy(par, U, h):
    n = len(par); s = [1]*n; k = [0]*n
    for v in range(n-1, 0, -1):
        if v not in U and par[v] not in U:
            s[par[v]] += s[v]; k[par[v]] += s[v] >= h
    return max([k[v] for v in range(n) if v not in U], default=0)
def bound(par):
    n = len(par); t = math.ceil(n**(1/3)-1e-9); s = [1]*n; k = [0]*n
    for v in range(n-1, 0, -1): s[par[v]] += s[v]; k[par[v]] += s[v] >= t
    U = {v for v in range(n) if k[v] > t}; assert len(U) <= n/(t*t) and heavy(par, U, t) <= t; return len(U)+t+heavy(par, U, t), 3*t
def mu(par, top):
    best = 10**9
    for h in range(2, len(par)+1):
        for u in range(top+1):
            if u+h >= best: break
            for U in itertools.combinations(range(len(par)), u): best = min(best, u+h+heavy(par, set(U), h))
    return best
if __name__ == "__main__":
    rnd = random.Random(1); w = 0
    for _ in range(4000):
        n = rnd.randint(2, 400); a = rnd.choice((1, 3, 20, 400)); par = [-1]+[rnd.randint(max(0, i-a), i-1) if rnd.random() < .5 else rnd.randint(0, min(i-1, int(n**.5))) for i in range(1, n)]; x, y = bound(par); assert x <= y; w = max(w, x/n**(1/3))
    print(f"upper bound: 4000 random trees to 400 nodes: |U|+h+d <= 3*ceil(n^(1/3)); largest ratio to n^(1/3) {w:.2f}")
    for b in (2, 3): p = family(b); m = mu(p, 3); assert m == b+2; print(f"family b={b}, n={len(p)}: exact mu = {m} (proved: b+2), n^(1/3) = {len(p)**(1/3):.2f}")
    for b in (5, 10, 30): p = family(b); print(f"family b={b}, n={len(p)}: the recipe gives {bound(p)[0]}, mu = b+2 = {b+2}")
