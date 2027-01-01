"""python3 leadtab.py <lead binary> n J   (J = 0: all j).  For every j: trees below the path, the least L_j(T)/L_j(path) over T not the path and which tree
(its degrees), trees whose next ratio L_j/L_(j-1) is below the path's; and, for spiders, leg splittings that lower L_j."""
import sys, subprocess, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from trees import *
b, n, J = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); T = all_trees(n)[n]; P = path(n)
out = subprocess.run([b, str(J)], input="".join(line(s) + "\n" for s in T), capture_output=True, text=True, check=True).stdout
L = {s: list(map(int, l.split())) for s, l in zip(T, out.splitlines())}; p = L[P]
def spider(legs):
    E, k = [], 0
    for l in legs:
        q = 0
        for _ in range(l): k += 1; E.append((q, k)); q = k
    return canon(adj_of(k + 1, E))
def parts(m, top):
    if m == 0: yield (); return
    for a in range(min(m, top), 0, -1):
        for r in parts(m - a, a): yield (a,) + r
S = []
for q in parts(n - 1, n - 1):
    for l in set(q):
        for a in range(1, l // 2 + 1):
            r = list(q); r.remove(l); r += [a, l - a]
            if len(q) > 1 or True: S.append((spider(q), spider(r)))
S = [(a, c) for a, c in S if a != c]
print("n=%d trees %d splittings %d" % (n, len(T), len(S)))
for j in range(len(p)):
    m = min((L[s][j] / p[j], s) for s in T if s != P); deg = sorted((len(a) for a in tree(m[1])), reverse=True)
    print(" j=%d path %d | below path %d | least lead %.4f at degrees %s.. leaves %d | next ratio below path %d | splittings that lower it %d" % (j + 1, p[j],
        sum(L[s][j] < p[j] for s in T), m[0], deg[:4], deg.count(1), sum(L[s][j] * p[j - 1] < p[j] * L[s][j - 1] for s in T) if j else 0, sum(L[c][j] < L[a][j] for a, c in S)), flush=True)
