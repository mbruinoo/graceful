# Standard Skolem sequences (as recalled; verified numerically below) and whether they admit an orientation.
import sys
def std(n):
    P = []
    if n % 4 == 0:
        s = n // 4
        P += [(4*s+r-1, 8*s-r+1) for r in range(1, 2*s+1)]
        P += [(r, 4*s-r-1) for r in range(1, s-1)]
        P += [(s+r+1, 3*s-r) for r in range(1, s-1)]
        P += [(s-1, 3*s), (s, s+1), (2*s, 4*s-1), (2*s+1, 6*s)]
    else:
        s = n // 4
        P += [(4*s+r+1, 8*s-r+3) for r in range(1, 2*s+1)]
        P += [(r, 4*s-r+1) for r in range(1, s+1)]
        P += [(s+r+2, 3*s-r+1) for r in range(1, s-1)]
        P += [(s+1, s+2), (2*s+1, 6*s+2), (2*s+2, 4*s+1)]
    return P
def is_skolem(n, P):
    cells = sorted(x for p in P for x in p)
    return cells == list(range(1, 2*n+1)) and sorted(b-a for a, b in P) == list(range(1, n+1))
def orient(n, P):
    # bipartite matching pairs -> values n+1..2n
    opts = []
    for a, b in P:
        i = b - a; o = []
        if n+1 <= b <= 2*n: o.append((b, 'L'))
        if n+1 <= b+i <= 2*n: o.append((b+i, 'U'))
        opts.append(o)
    match = {}
    def try_(k, seen):
        for v, _ in opts[k]:
            if v in seen: continue
            seen.add(v)
            if v not in match or try_(match[v], seen):
                match[v] = k; return True
        return False
    for k in range(len(P)):
        if not try_(k, set()): return None
    return {P[k]: v for v, k in match.items()}
for n in range(4, 50):
    if n % 4 not in (0, 1): continue
    P = std(n)
    print(n, "skolem" if is_skolem(n, P) else "NOT skolem", "orientable" if is_skolem(n,P) and orient(n, P) else "-")
