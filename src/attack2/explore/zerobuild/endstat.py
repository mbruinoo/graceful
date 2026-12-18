# endstat.py CHAIN : for the last moves of each build, the label of the old vertex each new vertex hangs on, as
# distance to the nearer end (min(p, m-p)), and the move kind. Shows where the end-game receivers sit.
import sys
from collections import Counter
C = Counter(); K = Counter()
blk = None
def proc(b):
    h = b[0].split(); n, r = int(h[2]), int(h[3]); ed = list(map(int, h[4:])); adj = {i: set() for i in range(n)}
    for i in range(0, len(ed), 2): adj[ed[i]].add(ed[i+1]); adj[ed[i+1]].add(ed[i])
    x = int(b[1].split()[2]); lab = {r: 0, x: 1}; out = []
    for ln in b[2:]:
        p = ln.split(); new = [tuple(map(int, t.split(':'))) for t in p[1:]]; k = len(new); m = len(lab) - 1 + k
        Xs = [q for q, w in new]; free = [z for z in range(m + 1) if z not in Xs]; lab = {v: free[z] for v, z in lab.items()}; old = set(lab)
        for q, w in new: lab[w] = q
        ds = []
        for q, w in new:
            par = [y for y in adj[w] if y in old]
            if par: ds.append(min(lab[par[0]], m - lab[par[0]]))
        out.append((p[0], ds, n - len(lab)))
    return out
for line in open(sys.argv[1]):
    line = line.strip()
    if line.startswith('TREE'): blk = [line]
    elif line == 'END': 
        o = proc(blk)
        for kind, ds, left in o:
            if left < 4:
                for d in ds: C[(left, min(d, 6))] += 1
            if left == 0: K[kind] += 1
        blk = None
    elif blk is not None: blk.append(line)
print("last-move kinds:", dict(K))
for left in range(4): print("vertices left after move =", left, ": parent distance-to-end histogram (6 = 6+):", [C[(left, d)] for d in range(7)])
