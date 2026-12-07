"""Clean cuts in standard labellings: path zigzag, star, caterpillars (alpha), and the best route per vertex.
For each vertex u: clean cuts (p, t) and u's distance d to the gap; 'proved' if d = t+1 (then every k >= 2t+1)."""
import sys
def clean_cuts(E, m):
    out = []
    for p in range(1, m+1):
        cross = {b-a for a, b in E if a < p <= b}; t = m - len(cross)
        if cross == set(range(t+1, m+1)): out.append((p, t))
    return out
def dist(x, p): return p - x if x < p else x - p + 1
def caterpillar(spine_leaves):
    """spine_leaves[i] = number of leaves on spine vertex i.  Standard alpha labelling (two counters)."""
    s = len(spine_leaves); m = s - 1 + sum(spine_leaves)
    lo, hi = 0, m; side = 0; lab = {}; E = []
    names = [('s', i) for i in range(s)]
    lab[('s', 0)] = lo; lo += 1
    for i in range(s):
        nb = [('l', i, j) for j in range(spine_leaves[i])] + ([('s', i+1)] if i+1 < s else [])
        for v in nb:
            if side == 0: lab[v] = hi; hi -= 1
            else: lab[v] = lo; lo += 1
            E.append(tuple(sorted((lab[('s', i)], lab[v]))))
        side ^= 1
    return sorted(E), m, lab
def report(name, E, m, names=None):
    assert sorted(b-a for a, b in E) == list(range(1, m+1)), "not graceful"
    cc = clean_cuts(E, m)
    print("%s: m=%d, clean cuts (p,t): %s" % (name, m, cc))
    best = {}
    for x in range(m+1):
        pr = [(2*t+1, p, t) for p, t in cc if dist(x, p) == t+1]
        best[x] = min(pr) if pr else None
    print("   per vertex label x: least k by the proved route (k0, p, t):", best)
if __name__ == "__main__":
    for m in (5, 6, 7, 8):
        zig = [0] ; lo, hi = 1, m; seq = [0]
        for i in range(m): seq.append(hi if i % 2 == 0 else lo); (hi := hi-1) if i % 2 == 0 else (lo := lo+1)
        E = sorted(tuple(sorted((seq[i], seq[i+1]))) for i in range(m))
        report("path zigzag %s" % seq, E, m)
    for m in (5, 6):
        report("star centre 0", [(0, j) for j in range(1, m+1)], m)
    for sl in ([2, 1, 2], [1, 2, 3], [3, 0, 3], [2, 2, 2, 2]):
        E, m, lab = caterpillar(sl); report("caterpillar %s labels %s" % (sl, {str(k): v for k, v in lab.items()}), E, m)
