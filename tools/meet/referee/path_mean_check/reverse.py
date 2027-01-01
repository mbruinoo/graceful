"""The signed count f, naming weights, blocked pairs and the reversal, by brute force on real shifts."""
import itertools, sys, random
from common import *

def run(n, every):
    cnt = dict(shifts=0, minus=0, moves=0, blocked=0, v0_end=0)
    maxpre = dict(inside=0, end=0, same=0)
    k = 0
    for t in trees(n):
        for x, y, Q, U, V, t2 in shifts(n, t):
            k += 1
            if k % every: continue
            cnt["shifts"] += 1
            E = {frozenset(e) for e in t}
            shared = [e for e in t if not (x in e and (set(e) - {x}) & set(U)) and not (y in e and (set(e) - {y}) & set(V))]
            qe = [tuple(Q[i:i+2]) for i in range(len(Q)-1)]
            inner = [e for e in shared if frozenset(e) not in {frozenset(q) for q in qe}]
            for d in range(1, n):
                strand = [list(range(s, n, d)) for s in range(d)]
                def fine(pos, edges): return all(abs(pos[a]-pos[b]) != d for a, b in edges)
                def a_(pos, z, B): return int(any(abs(pos[z]-pos[b]) == d for b in B))
                def f_(pos): return -(a_(pos,x,U)-a_(pos,y,U))*(a_(pos,x,V)-a_(pos,y,V))
                def swap(pos):
                    p = list(pos); p[x], p[y] = p[y], p[x]; return tuple(p)
                def key(pos): return min(pos, swap(pos))
                def w(K): return sum(fine(p, shared) for p in (K, swap(K)))
                sumf = miss_T = miss_T2 = 0
                minus = set()
                for pos in itertools.permutations(range(n)):
                    miss_T += fine(pos, t); miss_T2 += fine(pos, t2)
                    if not fine(pos, inner): continue
                    f = f_(pos)
                    assert f == f_(swap(pos))
                    if f and fine(pos, shared):
                        sumf += f
                    if f == -1: minus.add(key(pos))
                assert sumf == 2*(miss_T - miss_T2), "identity"
                pre = {}
                for M in minus:
                    at = {p: z for z, p in enumerate(M)}
                    full = x if a_(M,x,U)+a_(M,x,V) == 2 else y
                    other = y if full == x else x
                    P, O = M[full], M[other]
                    assert a_(M,other,U) == 0 == a_(M,other,V)
                    cnt["minus"] += 1
                    images = []
                    if P % d == O % d:
                        lo, hi = sorted((P, O))
                        slots = list(range(lo+d, hi, d))
                        assert len(slots) >= 2
                        images.append((slots, "same"))
                    else:
                        SP, SO = strand[P % d], strand[O % d]
                        i, j = SP.index(P), SO.index(O)
                        Xs = [SP[i+1:], SP[:i][::-1]]
                        Ys = [s for s in (SO[j+1:], SO[:j][::-1]) if s]
                        kind = "inside" if len(Ys) == 2 else "end"
                        assert len(Ys) >= 1 or len(SO) == 1
                        vv = 0
                        for X in Xs:
                            for Y in Ys:
                                if frozenset((at[X[-1]], at[Y[-1]])) in E:
                                    cnt["blocked"] += 1; continue
                                vv += 1
                                images.append((X + Y[::-1], kind))
                        if w(M):
                            if kind == "inside": assert vv >= 1
                            elif vv == 0: cnt["v0_end"] += 1
                            if len(SP) <= 3 and len(SO) <= 3:
                                assert vv >= (2 if kind == "inside" else 1), "short strands"
                    for slots, kind in images:
                        new = list(M)
                        for s, r in zip(slots, slots[::-1]): new[at[r]] = s
                        new = tuple(new)
                        assert fine(new, inner), "rest not fine"
                        assert f_(new) == 1, "not plus"
                        assert w(key(new)) >= w(M), "weight drops"
                        back = list(new); at2 = {p: z for z, p in enumerate(new)}
                        for s, r in zip(slots, slots[::-1]): back[at2[r]] = s
                        assert key(tuple(back)) == M
                        cnt["moves"] += 1
                        if w(M): pre.setdefault((key(new), kind), set()).add(M)
                for (_, kind), s in pre.items():
                    maxpre[kind] = max(maxpre[kind], len(s))
                assert maxpre["inside"] <= 2 and maxpre["end"] <= 1 and maxpre["same"] <= 1
    print("n", n, cnt, "largest number of preimages", maxpre, flush=True)

for a in sys.argv[1:]:
    n, every = map(int, a.split(":"))
    run(n, every)
