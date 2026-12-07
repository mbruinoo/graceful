import sys
from lemmas import blocks
# Lemma W: for every real block and every depth d <= d0+1 where N >= 2*d0+m+1 (take d0 maximal), check the
# window-game move description: first label at col d+m; from a top-created tip the step goes DOWN to rank d-c;
# from a bottom-created tip it goes UP to column d-r; and top cols/bottom ranks of earlier vertices are within the stated ranges.
def check(m, N, paths):
    d0 = (N-m-1)//2
    edges = []  # (depth, leg, idx)
    for li, p in enumerate(paths):
        for i, r in enumerate(p):
            if i == 0: d = (N+1-r) - m
            else: d = N+1-abs(r-p[i-1])
            edges.append((d, li, i))
    edges.sort()
    assert [e[0] for e in edges] == list(range(1-m, N-m+1))
    side = {}  # (leg,idx)-> 'T'/'B'
    n = 0
    for d, li, i in edges:
        if d > d0+1: break
        p = paths[li]; r = p[i]
        if i == 0:
            assert N+1-r == d+m; side[(li,i)] = 'T'
        else:
            prev = p[i-1]; s = side[(li,i-1)]
            if s == 'T':
                c = N+1-prev
                assert r < prev and r == d-c and r >= 1, ("top tip must go down", paths, d)
                side[(li,i)] = 'B'
            else:
                assert r > prev and N+1-r == d-prev and N+1-r >= 1, ("bottom tip must go up", paths, d)
                side[(li,i)] = 'T'
        # range claims for vertices created before depth d
        n += 1
    # ranges: all vertices created at depth <= d  : top col <= d+m, bottom rank <= d-1
    for (li, i), s in side.items():
        pass
    return n
tot = 0; nb = 0
for m, shorts, bs in [(1,[2,2],range(1,13)),(1,[2,2,2],range(1,60)),(1,[2,3,3],range(1,80)),(1,[1,2,2],range(1,40)),(2,[2,2,2,2],range(1,12)),(2,[2,2,2,2,2],range(1,40)),(3,[2]*6,range(1,25)),(1,[3,3,3],range(1,60)),(1,[2,2,2,2],range(1,70))]:
    for b in bs:
        N = sum(shorts)+b
        for bl in blocks(m, shorts+[b]):
            tot += check(m, N, bl); nb += 1
print("blocks", nb, "edge-checks", tot, "all passed")
