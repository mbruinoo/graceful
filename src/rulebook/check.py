"""Second program, from the definitions: the pair of positions in the write-up. Two 10-node trees, the same numbers placed.
python3 check.py"""
from itertools import permutations

A = "0-1 0-2 0-3 1-4 1-5 2-6 2-7 4-8 6-9"
B = "0-1 0-2 0-3 1-4 1-5 2-6 3-7 4-8 6-9"

N = 10

def adj(s):
    g = {i: set() for i in range(N)}
    for e in s.split():
        a, b = map(int, e.split("-")); g[a].add(b); g[b].add(a)
    return g

def code(g, live, v, p=None):
    return "(" + "".join(sorted(code(g, live, w, v) for w in g[v] & live if w != p)) + ")"

def dist(g, live, s):
    d, q = {s: 0}, [s]
    for v in q:
        for w in g[v] & live:
            if w not in d:
                d[w] = d[v] + 1; q.append(w)
    return d

def cuts(g):
    """cut the end star with most leaves (tie: smallest code of the rest) until diameter <= 2"""
    live, steps = set(g), []
    while True:
        ds = {v: dist(g, live, v) for v in live}
        D = max(max(d.values()) for d in ds.values())
        if D <= 2:
            c = max(sorted(live), key=lambda v: len(g[v] & live))
            return [(None, c, sorted(g[c] & live))] + steps[::-1]
        ends = {v for v in live if max(ds[v].values()) == D}
        cand = []
        for c in sorted({w for v in ends for w in g[v] & live}):
            L = [w for w in g[c] & live if len(g[w] & live) == 1]
            (j,) = [w for w in g[c] & live if w not in L]
            cand.append((-len(L), code(g, live - set(L) - {c}, j), c, j, L))
        _, _, c, j, L = min(cand)
        steps.append((j, c, L)); live -= set(L) | {c}

def runs(S):
    return sum(1 for x in S if x - 1 not in S)

def build(steps, i, num, used, lens):
    if i == len(steps):
        return True
    j, c, L = steps[i]
    k = len(L)
    for x in set(range(N)) - used:
        E = set(lens)
        if j is not None:
            l = abs(x - num[j])
            if l in E:
                continue
            E.add(l)
        for s in range(N - k + 1):
            R = set(range(s, s + k))
            if R & used or x in R or not (s > x or s + k - 1 < x):
                continue
            if j is not None and (s > x) != (num[j] > x):
                continue
            F = [abs(r - x) for r in R]
            if E & set(F) or runs(E | set(F)) > 2:
                continue
            if any(build(steps, i + 1, {**num, c: x, **dict(zip(order, sorted(R)))}, used | R | {x}, E | set(F)) for order in permutations(L)):
                return True
    return False

def next_stars(tree, joint, other):
    """the core is the one edge joint-other, numbered 1 and 7; which next stars (centre, leaf numbers) can be completed?"""
    steps = cuts(adj(tree))
    _, c0, L0 = steps[0]
    assert {c0, L0[0]} == {joint, other}
    num = {joint: 1, other: 7}
    j, c, L = steps[1]
    assert j == joint
    out = []
    for x in set(range(N)) - {1, 7}:
        l = abs(x - 1)
        for s in range(N - len(L) + 1):
            R = set(range(s, s + len(L)))
            F = [abs(r - x) for r in R]
            E = {6, l} | set(F)
            if R & {1, 7, x} or not (s > x or s + len(L) - 1 < x) or (s > x) != (1 > x):
                continue
            if len(E) != 2 + len(F) or l == 6 or runs(E) > 2:
                continue
            if any(build(steps, 2, {**num, c: x, **dict(zip(o, sorted(R)))}, {1, 7, x} | R, E) for o in permutations(L)):
                out.append((x, s))
    return len(L), out

if __name__ == "__main__":
    a, b = next_stars(A, 6, 9), next_stars(B, 4, 8)
    print("A leaves %d, winning (centre, lowest leaf):" % a[0], a[1])
    print("B leaves %d, winning (centre, lowest leaf):" % b[0], b[1])
    print("shared:", sorted(set(a[1]) & set(b[1])))
