# checkg.py TREES RESULTS..: separate check of gsa.cpp's lines: graceful, v on slot 0, every leaf class (not the spares) has a leaf that comes off alone, or in a true pair, leaving a graceful line
import sys
from check import orbits
def gr(o, E):
    p = {x: i for i, x in enumerate(o)}; return sorted(abs(p[a] - p[b]) for a, b in E if a in p and b in p) == list(range(1, len(o)))
T = [l.split() for l in open(sys.argv[1])]; good = bad = op = 0
for l in open(sys.argv[2]):
    h, s = l.split('|'); i = int(h.split()[0]); o = list(map(int, s.split()))
    if not o: op += 1; continue
    v = int(T[i][0]); E = [tuple(map(int, e.split('-'))) for e in T[i][2:]]; deg = {}; nb = {}
    for a, b in E:
        for x, y in ((a, b), (b, a)): deg[x] = deg.get(x, 0) + 1; nb[x] = y
    lf = [x for x in deg if deg[x] == 1 and x != v]; C = orbits(v, E); cut = lambda *S: gr([x for x in o if x not in S], E); one = {y for y in lf if cut(y)}; ok = {C[y] for y in one}
    for y in lf:
        if C[y] not in ok and nb[y] != v: ok |= {C[y] for z in lf if z != y and y not in one and z not in one and cut(y, z)}
    g = sorted(o) == list(range(len(E) + 1)) and o[0] == v and gr(o, E) and all(C[y] in ok for y in lf if nb[y] != v); good += g; bad += not g
print(sys.argv[2], 'form G lines checked', good, 'bad', bad, 'open', op)
