# chkuniv.py TREES RESULTS: separate check of the lines printed by climbbig: graceful, v on slot 0, the tree is the given one, and every
# leaf-carrying dot w <> v has a leaf y such that L - y, or L - y - z for one other leaf z, closes up to a graceful line. Shares no code.
import sys
def graceful(order, edges):
    pos = {x: i for i, x in enumerate(order)}; return sorted(abs(pos[a] - pos[b]) for a, b in edges) == list(range(1, len(order)))
T = [l.split() for l in open(sys.argv[1]) if l.strip()]; ok = bad = 0
for l in open(sys.argv[2]):
    f = l.split()
    if 'UNIVERSAL' not in f: continue
    t = T[int(f[0])]; v = int(t[0]); E = [tuple(map(int, e.split('-'))) for e in t[2:]]; o = [int(x) for x in f[-1].strip(',').split(',')]; deg = {}
    for a, b in E: deg[a] = deg.get(a, 0) + 1; deg[b] = deg.get(b, 0) + 1
    par = {a: b for e in E for a, b in (e, e[::-1]) if deg[a] == 1}; lv = [y for y in par if y != v]
    def cut(S): return graceful([x for x in o if x not in S], [e for e in E if e[0] not in S and e[1] not in S])
    good = graceful(o, E) and o[0] == v and sorted(o) == list(range(len(E) + 1)); one = {y for y in lv if cut({y})}; done = {par[y] for y in one}
    for w in {par[y] for y in lv} - {v} - done: good &= any(cut({y, z}) for y in lv if par[y] == w for z in lv if z != y)
    ok += good; bad += not good
print('universal lines checked', ok, 'bad', bad)
