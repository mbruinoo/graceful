# Small independent Python toolkit for placements (labels 0..m, one bracket per length 1..m).
# A placement is a tuple E of edges (lo, hi) indexed by length: E[d-1] = (lo, lo+d).
from functools import lru_cache

def norm(edges):
    m = len(edges); E = [None] * m
    for a, b in edges:
        a, b = min(a, b), max(a, b); d = b - a
        assert 1 <= d <= m and E[d - 1] is None, ('not graceful', edges)
        E[d - 1] = (a, b)
    return tuple(E)

def adj(E):
    m = len(E); nb = [[] for _ in range(m + 1)]
    for a, b in E: nb[a].append(b); nb[b].append(a)
    return nb

def removable(E):
    """leaves v whose bracket length r has: bracket d passes strictly over v iff d > r (Lemma LR)."""
    m = len(E); nb = adj(E); out = []
    for v in range(m + 1):
        if len(nb[v]) != 1: continue
        r = abs(nb[v][0] - v)
        if all((a < v < b) == (b - a > r) for a, b in E): out.append(v)
    return out

def remove(E, v):
    m = len(E); r = None
    for a, b in E:
        if v in (a, b): r = b - a
    F = []
    for a, b in E:
        if v in (a, b): continue
        sh = lambda x: x - 1 if x > v else x
        F.append((sh(a), sh(b)))
    return norm(F)

def catalogue(E):
    """all insertions (g, t, r): new point at gap g (before old label g), joined to old label t, length r."""
    m = len(E); out = []
    for g in range(m + 2):
        C = [b - a for a, b in E if a <= g - 1 and b >= g]
        r = m + 1 - len(C)
        if C and min(C) != r: continue
        for t in (g - r, g + r - 1):
            if 0 <= t <= m: out.append((g, t, r))
    return out

def insert(E, g, t):
    sh = lambda x: x + 1 if x >= g else x
    return norm([(sh(a), sh(b)) for a, b in E] + [(g, sh(t))])

@lru_cache(maxsize=None)
def buildable(E):
    if len(E) <= 1: return True
    return any(buildable(remove(E, v)) for v in removable(E))

def build_sequence(E):
    """list of placements from one edge to E, each obtained from the previous by one insertion."""
    seq = [E]
    while len(E) > 1:
        for v in removable(E):
            F = remove(E, v)
            if buildable(F): E = F; seq.append(E); break
        else: return None
    return seq[::-1]

def draw(E, mark=()):
    """ASCII: labels on a line, one row per bracket, longest on top."""
    m = len(E); rows = []
    for d in range(m, 0, -1):
        a, b = E[d - 1]
        s = [' '] * (3 * m + 3)
        for x in range(3 * a + 1, 3 * b + 1): s[x] = '-'
        s[3 * a + 1] = '+'; s[3 * b + 1] = '+'
        rows.append(f'{d:3d} ' + ''.join(s).rstrip())
    rows.append('    ' + ''.join(f'{x:<3d}' if x not in mark else f'{str(x)+"*":<3s}' for x in range(m + 1)))
    return '\n'.join(rows)

def is_leafy(E):
    nb = adj(E)
    return all(len(nb[v]) <= 1 or any(len(nb[w]) == 1 for w in nb[v]) for v in range(len(nb)))
