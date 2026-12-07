# defect.py N : every tree placement on n <= N vertices, every vertex w that is BLOCKED (no usable gap has w as receiver).
# Force a new leaf onto w at each gap g (labels >= g shift up; the labelling of T+leaf may miss lengths).
# Report: least number of missing lengths over g; least number of label swaps (transpositions, up to 2) that turn some
# forced insertion into a graceful labelling of T+leaf; and what the repairing single swap involves.
import sys, itertools
from collections import Counter
def placements(n):
    m = n - 1; out = []
    def rec(d, E, comp):
        if d == 0: out.append(tuple(E)); return
        for a in range(0, m - d + 1):
            x, y = comp[a], comp[a + d]
            if x == y: continue
            c2 = [x if c == y else c for c in comp]; rec(d - 1, E + [(a, a + d)], c2)
    rec(m, [], list(range(n))); return out
def missing(E, M):  # E on labels 0..M with M edges
    return M - len({b - a for a, b in E})
def force(E, g, w):
    sh = lambda x: x + (x >= g); F = [(sh(a), sh(b)) for a, b in E]; ww = sh(w); F.append((min(g, ww), max(g, ww))); return F
def swap(F, i, j):
    t = lambda x: j if x == i else i if x == j else x
    return [(min(t(a), t(b)), max(t(a), t(b))) for a, b in F]
if __name__ == '__main__':
    N = int(sys.argv[1])
    for n in range(4, N + 1):
        m = n - 1; M = m + 1; cases = 0; dmin = Counter(); smin = Counter(); kind = Counter()
        for E in placements(n):
            for w in range(n):
                usable = False
                for g in range(0, m + 2):
                    if missing(force(E, g, w), M) == 0: usable = True; break
                if usable: continue
                cases += 1; Fs = [force(E, g, w) for g in range(0, m + 2)]
                dmin[min(missing(F, M) for F in Fs)] += 1
                best = 3; how = None
                for g, F in enumerate(Fs):
                    for i, j in itertools.combinations(range(M + 1), 2):
                        G = swap(F, i, j)
                        if missing(G, M) == 0:
                            best = 1; ww = w + (w >= g)
                            how = 'new leaf swapped' if g in (i, j) else 'w swapped' if ww in (i, j) else 'two other vertices'
                            break
                    if best == 1: break
                if best > 1 and n <= 7:
                    for F in Fs:
                        for i, j in itertools.combinations(range(M + 1), 2):
                            G = swap(F, i, j)
                            for k, l in itertools.combinations(range(M + 1), 2):
                                if missing(swap(G, k, l), M) == 0: best = 2; break
                            if best == 2: break
                        if best == 2: break
                smin[best] += 1
                if how: kind[how] += 1
        print(f"n={n}: blocked (placement, vertex) pairs {cases}; least missing lengths {dict(sorted(dmin.items()))}; "
              f"least swaps to repair (3 = more than {'2' if n <= 7 else '1'}) {dict(sorted(smin.items()))}; first repairing swap found {dict(kind)}"); sys.stdout.flush()
