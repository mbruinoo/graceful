# treecheck.py -- independent check from the tree definition (shares no code with the searches).
# Input: a solution of problem Q (lists p, h, f indexed by d = 1..J).  Builds the Lemma 22.1 labelling of
# S(J,3,M) (q = 1: one top leaf; q = 2: plus bottom leaf J+d) and checks: shape S(J,3,M), labels 0..m once,
# lengths 1..m once, centre 0, lengths strictly decreasing along every path away from 0.


def labelling(J, p, h, f, M, q):
    m = J * (3 + M)
    stems = []
    for d in range(1, J + 1):
        c1, c2, c3 = p[d], d, h[d]
        path = [m - c1, c2, m - c3]
        leaves = [m - f[d]]
        if q == 2:
            leaves.append(J + d)
        leaves += [m - (c3 + J + d + J * t) for t in range(M - q)]
        stems.append((path, leaves))
    return m, stems


def tree_ok(J, M, m, stems):
    if m != J * (3 + M) or len(stems) != J:
        return False
    labs = [0]; lens = []
    for path, leaves in stems:
        if len(path) != 3 or len(leaves) != M:
            return False
        prev, pl = 0, None
        for v in path:
            l = abs(v - prev)
            if pl is not None and not l < pl:
                return False
            lens.append(l); labs.append(v); prev, pl = v, l
        for v in leaves:
            l = abs(v - prev)
            if not l < pl:
                return False
            lens.append(l); labs.append(v)
    n = m + 1
    seen = bytearray(n)
    for v in labs:
        if v < 0 or v > m or seen[v]:
            return False
        seen[v] = 1
    seen = bytearray(n)
    for l in lens:
        if l < 1 or l > m or seen[l]:
            return False
        seen[l] = 1
    return len(labs) == n and len(lens) == m


def check(J, p, h, f, Ms=(1, 2, 3, 7), q=1):
    return all(tree_ok(J, M, *labelling(J, p, h, f, M, q)) for M in Ms if M >= q)


def core_of(J, p, h, f, q):
    """the core in coord_core.py format"""
    core = []
    for d in range(1, J + 1):
        lv = [[True, f[d]]] + ([[False, J + d]] if q == 2 else [])
        core.append([[p[d], d, h[d]], lv, J + d])
    return {"J": J, "A": 3, "q": q, "core": core}
