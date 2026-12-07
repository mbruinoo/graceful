# A construction kit. An object is a set of pairs (a, b), a < b, on the points 0..m, forming a tree with one pair
# of each length b - a = 1..m.  Every tool returns a new object, or None when it does not apply.
def ok(E):
    E = sorted(E); m = len(E); n = m + 1
    if sorted(b - a for a, b in E) != list(range(1, n)) or any(a < 0 or b > m for a, b in E): return False
    p = list(range(n))
    def f(x):
        while p[x] != x: p[x] = p[p[x]]; x = p[x]
        return x
    for a, b in E:
        a, b = f(a), f(b)
        if a == b: return False
        p[a] = b
    return True
def _open(E, cells):                      # make room: new empty cells at the given final positions
    cells = sorted(cells); F = []
    for a, b in E:
        for c in cells:
            if a >= c: a += 1
            if b >= c: b += 1
        F.append((a, b))
    return F
def grow(E, p, s):                        # one new point at cell p, joined on side s (+1 / -1) by the one free length
    F = _open(E, [p]); n = len(F) + 1; L = {b - a for a, b in F}
    r = [d for d in range(1, n + 1) if d not in L]
    if len(L) < len(F) or len(r) != 1: return None
    x = p + s * r[0]; G = F + [(min(p, x), max(p, x))]
    return frozenset(G) if 0 <= x <= n and ok(G) else None
def grow2(E, p, q, s):                    # a path of two new points: new cells p < q, one of them joined to an old point
    F = _open(E, [p, q]); n = len(F) + 2; g = q - p; L = {b - a for a, b in F}
    r = [d for d in range(1, n + 1) if d not in L and d != g]
    if len(L) < len(F) or g in L or len(r) != 1: return None
    near = p if s in (1, -1) else q; x = near + (1 if s > 0 else -1) * r[0]
    G = F + [(p, q), (min(near, x), max(near, x))]
    return frozenset(G) if 0 <= x <= n and x not in (p, q) and ok(G) else None   # s = +1, -1: joined at p; s = +2, -2: joined at q
def shrink(E, v):                         # delete point v if it has one pair, close the cell
    if sum(v in e for e in E) != 1: return None
    G = [(a - (a > v), b - (b > v)) for a, b in E if v not in (a, b)]
    return frozenset(G) if G and ok(G) else None
def jump(E, d, a):                        # move the pair of length d so that it starts at a
    G = [e for e in E if e[1] - e[0] != d] + [(a, a + d)]
    return frozenset(G) if ok(G) else None
def mirror(E):
    m = len(E); return frozenset((m - b, m - a) for a, b in E)
def scale(E, k, extra=0):                 # multiply labels by k, hang every unused label at 0
    m = len(E); top = k * m + extra; G = [(k * a, k * b) for a, b in E]; used = {x for e in G for x in e}
    G += [(0, x) for x in range(1, top + 1) if x not in used]
    return frozenset(G) if ok(G) else None
def bundle12(E, a, b):                    # at point 0: a new single points and b <= 2m+1 new paths of two, all at once
    m = len(E); j, odd = (b - 1) // 2, b % 2 == 1
    if b < 1 or b > 2 * m + 1 or 2 * a + b < 2 * m + (1 if odd else 2): return None
    G = list(E); used = set()
    for i in range(b):
        p = (j + i) % (2 * j + 1) if odd else (2 * j - 2 * i if i <= j else 4 * j + 3 - 2 * i)
        s2 = m + 1 + i; f1 = 2 * m + 2 + i + p
        G += [(0, f1), (s2, f1)]; used |= {s2, f1}
    x = m + 1
    while len(G) < m + a + 2 * b:
        if x not in used: G.append((0, x))
        x += 1
    return frozenset(G) if ok(G) else None
def bundle13(E, a, b):                    # at point 0: a new single points and b (odd, b <= 2m+1) new paths of three
    m = len(E); h = (b - 1) // 2; c = m + 1 + h
    if b % 2 == 0 or b > 2 * m + 1 or a < 2 * m + 1 - b: return None
    tau = lambda u: h - ((u + 2 * h) % b); G = list(E); used = set()
    for u in range(-h, h + 1):
        P = [3 * c + u, c + tau(u), 2 * c + tau(tau(u))]
        G += [(0, P[0]), (P[1], P[0]), (min(P[1], P[2]), max(P[1], P[2]))]; used |= set(P)
    x = m + 1
    while len(G) < m + a + 3 * b:
        if x not in used: G.append((0, x))
        x += 1
    return frozenset(G) if ok(G) else None
START = frozenset({(0, 1)})
