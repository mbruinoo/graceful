# hered.py DATA mmax : hereditary statements for U = {LD placements in which every vertex is an L-or-D receiver}.
#  H1: every tree, every leaf l: some P in U with l removable and P - l in U.
#  H2: every tree, every leaf pair: some P in U with the pair removable (jointly) and P - pair in U.
#  H0: every tree, every leaf l: some LD P with l removable to an LD placement (= c2, for comparison).
import sys; sys.path.insert(0, '.'); import atlasq, numpy as np
A = atlasq.Atlas(sys.argv[1]); mmax = int(sys.argv[2])
fmt = lambda T: ' '.join('%d-%d' % e for e in T.edges)
def keyof(E):
    k = 0
    for a, b in E: a, b = min(a, b), max(a, b); k |= a << (4 * (b - a - 1))
    return k
def dist(t, a, b):
    nb = {}
    for x, y in t.edges: nb.setdefault(x, []).append(y); nb.setdefault(y, []).append(x)
    D = {a: 0}; Q = [a]
    for x in Q:
        for y in nb[x]:
            if y not in D: D[y] = D[x] + 1; Q.append(y)
    return D[b]
U = {}
for m in range(1, mmax + 1):
    R = A.records(m); full = (1 << (m + 1)) - 1
    sel = (R['flags'] & 4 > 0) & (((R['Lr'] | R['Dr']) & full) == full)
    U[m] = set(int(k) for k in R['key'][sel])
for m in range(3, mmax + 1):
    T = A.trees(m); got1 = {}; got2 = {}
    R = A.records(m); full = (1 << (m + 1)) - 1
    sel = (R['flags'] & 4 > 0) & (((R['Lr'] | R['Dr']) & full) == full)
    for r in R[sel]:
        t = int(r['tree']); P = atlasq.Placement(A, m, r, T[t]); orb = T[t].vorb
        for l in P.removableB:
            if keyof(P.remove([l])) in U[m - 1]: got1.setdefault(t, set()).add(orb[P.vert(l)])
        if int(r['nRPB']) and m - 2 >= 1:
            L = P.leaves()
            for i in range(len(L)):
                for j in range(i + 1, len(L)):
                    E = P.remove([L[i], L[j]])
                    if E is not None and keyof(E) in U[m - 2]:
                        a, b = P.vert(L[i]), P.vert(L[j])
                        # pair orbit: closed later by checking all leaf pairs against orbit-equivalent pairs
                        got2.setdefault(t, set()).add((a, b)); got2[t].add((b, a))
    bad1 = []; bad2 = []
    for t in T:
        lv = t.leaves(); o = t.vorb
        if any(o[l] not in got1.get(t.id, set()) for l in lv): bad1.append((t, [l for l in lv if o[l] not in got1.get(t.id, set())]))
        # pair orbits via the orbit table in the trees file is not exported; use the set of D/remPair orbit-closed
        # pairs from the atlas as reference: a leaf pair is covered if an automorphic image was hit.  Approximate
        # the pair-orbit test by (vorb[a], vorb[b], dist(a,b)) -- exact for trees of this size? No: report both.
        hit = got2.get(t.id, set())
        sig = lambda a, b: t.pair_orbit(a, b)
        hs = set(sig(a, b) for a, b in hit)
        miss = [(a, b) for a in lv for b in lv if a < b and sig(a, b) not in hs]
        if miss: bad2.append((t, miss))
    print('n=%2d trees %d | H1 fails %d %s | H2 fails %d %s' % (
        m + 1, len(T), len(bad1), ('[%s] leaves %s' % (fmt(bad1[0][0]), bad1[0][1])) if bad1 else '',
        len(bad2), ('[%s] pairs %s' % (fmt(bad2[0][0]), bad2[0][1][:4])) if bad2 else ''), flush=True)
