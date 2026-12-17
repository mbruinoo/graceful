# chainB.py : chains of L, D and B moves on a labelled tree, and a replay checker from the definitions.
# Chain file format (extends search2/verify_chain.py):
#   tree u v u v ...            target tree (vertex ids)
#   seed a b                    start: one edge, a -> label 0, b -> label 1
#   L g p w                     new label g (labels >= g shift up 1); new vertex w is a leaf on the vertex at OLD label p
#   D g1 g2 pa wa pb wb         two new labels g1 and g2+1 (as in verify_chain.py)
#   B g p y v0 q0 v1 q1 ...     block move: labels >= g shift up by b; new vertices v_i get labels g+q_i; the block
#                               vertices must induce a tree of the target whose labels q_i are graceful on 0..b-1;
#                               connector = target edge from the vertex at OLD label p to the block vertex with q = y.
import sys

def graceful(lab, E):
    m = len(lab) - 1
    if sorted(lab.values()) != list(range(m + 1)): return False
    d = sorted(abs(lab[u] - lab[v]) for u, v in map(tuple, E) if u in lab and v in lab)
    return d == list(range(1, m + 1))

def replay(lines, verbose=False):
    L = [l.split() for l in lines if l.strip()]
    t = list(map(int, L[0][1:])); E = set(frozenset(t[i:i + 2]) for i in range(0, len(t), 2)); n = len(E) + 1
    a, b = int(L[1][1]), int(L[1][2]); assert frozenset((a, b)) in E
    lab = {a: 0, b: 1}; cnt = {'L': 0, 'D': 0, 'B': 0}; allcross = []
    assert graceful(lab, E)
    for l in L[2:]:
        x = list(map(int, l[1:])); m = len(lab) - 1; inv = {z: v for v, z in lab.items()}
        if l[0] == 'L':
            g, p, w = x; assert 0 <= g <= m + 1 and w not in lab; u = inv[p]; assert frozenset((u, w)) in E
            lab = {v: z + (z >= g) for v, z in lab.items()}; lab[w] = g
        elif l[0] == 'D':
            g1, g2, pa, wa, pb, wb = x; assert 0 <= g1 <= g2 <= m + 1 and wa not in lab and wb not in lab and wa != wb
            u, v = inv[pa], inv[pb]; assert frozenset((u, wa)) in E and frozenset((v, wb)) in E
            lab = {y: z + (z >= g1) + (z >= g2) for y, z in lab.items()}; lab[wa] = g1; lab[wb] = g2 + 1
        else:
            g, p, y = x[:3]; blk = dict(zip(x[3::2], x[4::2])); bb = len(blk)
            assert 0 <= g <= m + 1 and all(v not in lab for v in blk) and sorted(blk.values()) == list(range(bb))
            assert graceful(blk, E)                                    # the block is a graceful tree placement on 0..b-1
            yv = [v for v, q in blk.items() if q == y][0]; u = inv[p]; assert frozenset((u, yv)) in E
            # record whether every old bracket crosses g (the B precondition); the result is checked below anyway
            allcross.append(all(min(lab[s], lab[r]) <= g - 1 < max(lab[s], lab[r]) for s, r in map(tuple, E) if s in lab and r in lab))
            lab = {v: z + bb * (z >= g) for v, z in lab.items()}
            for v, q in blk.items(): lab[v] = g + q
        cnt[l[0]] += 1
        assert graceful(lab, E), (l, lab)
    assert len(lab) == n
    return n, cnt, allcross, lab

if __name__ == "__main__":
    for p in sys.argv[1:]:
        n, cnt, ac, lab = replay(open(p).read().splitlines())
        print(p, "n=%d" % n, "L=%d D=%d B=%d" % (cnt['L'], cnt['D'], cnt['B']), "B-gaps all-crossing:", ac, "OK")
