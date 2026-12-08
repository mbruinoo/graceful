# Independent check of a band labelling: (1) graceful (edge differences = 1..m), (2) the labelled tree is
# F(beta,s,k), (3) a build exists: start from the star (nested => caterpillar by end insertions) and
# insert the arm leaves one at a time, every insertion checked against Lemma IC (crossing set = r..m,
# receiver = g-r or g+r-1) and gracefulness re-checked.  Insertion order = reverse of a greedy peel by
# the definition of a removable leaf (no use of the band theory).
import sys
def removable(pos, E, v):
    # pos: vertex->label; v leaf; bracket d passes strictly over v iff d > r
    r = None
    for a, b in E:
        if v in (a, b): r = abs(pos[a] - pos[b])
    x = pos[v]
    for a, b in E:
        lo, hi = sorted((pos[a], pos[b]))
        if (lo < x < hi) != (hi - lo > r): return False
    return True
def check(lab, E, leaves_to_peel, beta, s, k):
    n = len(lab); m = n - 1
    assert sorted(lab.values()) == list(range(n)), 'labels'
    assert sorted(abs(lab[a] - lab[b]) for a, b in E) == list(range(1, m + 1)), 'not graceful'
    # tree shape
    deg = {v: 0 for v in lab}
    for a, b in E: deg[a] += 1; deg[b] += 1
    c = [v for v in lab if deg[v] == beta + k]; assert len(c) >= 1, 'no centre'
    c = c[0]; nb = [b if a == c else a for a, b in E if c in (a, b)]
    assert sorted(deg[v] for v in nb) == [1] * beta + [s + 1] * k, 'not F(beta,s,k)'
    assert sum(1 for v in lab if deg[v] == 1) == beta + s * k, 'not F(beta,s,k)'
    # peel greedily (any removable leaf among remaining arm leaves), reindexing labels by rank
    rem = set(leaves_to_peel); Ecur = list(E); order = []
    while rem:
        verts = sorted({x for e in Ecur for x in e}, key=lambda v: lab[v]); pos = {v: i for i, v in enumerate(verts)}
        for v in sorted(rem, key=lambda v: -lab[v]):
            if removable(pos, Ecur, v):
                order.append(v); rem.remove(v); Ecur = [e for e in Ecur if v not in e]; break
        else: return 'stuck after %d peels' % len(order)
    # forward replay from the remaining tree (must be the star with centre at an end = nested)
    verts = sorted({x for e in Ecur for x in e}, key=lambda v: lab[v]); pos = {v: i for i, v in enumerate(verts)}
    br = sorted((tuple(sorted((pos[a], pos[b]))) for a, b in Ecur), key=lambda t: t[1] - t[0])
    for i in range(1, len(br)): assert br[i-1][0] >= br[i][0] and br[i-1][1] <= br[i][1], 'seed not nested'
    cur = list(verts); Ecur = list(Ecur)
    for v in reversed(order):
        (u,) = [a if b == v else b for a, b in E if v in (a, b)]
        g = sum(1 for w in cur if lab[w] < lab[v]); P = {w: i for i, w in enumerate(cur)}; mm = len(Ecur)
        C = [abs(P[a] - P[b]) for a, b in Ecur if min(P[a], P[b]) <= g - 1 and max(P[a], P[b]) >= g]
        r = mm + 1 - len(C)
        assert sorted(C) == list(range(r, mm + 1)), 'Lemma IC fails'
        assert P[u] in (g - r, g + r - 1), 'receiver'
        cur.insert(g, v); Ecur.append((u, v))
        P = {w: i for i, w in enumerate(cur)}
        assert sorted(abs(P[a] - P[b]) for a, b in Ecur) == list(range(1, len(Ecur) + 1))
    assert sorted(cur, key=lambda w: lab[w]) == cur
    return 'OK'
