"""Doubling (Broersma and Hoede 1999, Theorem 3) keeps the property P: equally many nodes in both colours, and every node takes every number of its
side in an alpha-labelling (and, turned over, every number of the other side). notes/new_trees_from_placement_26dec.md, section 9.
  python3 doubling.py [seeds] [random seed]      needs ./place; about a minute
Seed L = good caterpillar with equal colours, or a path; T = random tree with a perfect matching whose contraction is L; T' the same over T.
Checks: every node of T on every number (from the definition); of T' the same for a random sample; T and T' joined to random graceful trees B of
exactly |T| nodes, by an edge at random nodes."""
import random, sys
from join import caterpillar, in_U2, sides, graceful, ask
def alpha(n, e, f, low):
    return graceful(n, e, f) and all((f[v] < n//2) == low[v] for v in range(n))
def over(n, e):
    """random tree with pairs (2i, 2i+1) contracting to (n, e)"""
    return 2*n, [(2*i, 2*i+1) for i in range(n)] + [(2*a+random.randint(0, 1), 2*b+random.randint(0, 1)) for a, b in e]
def on(tower, v, l):
    """alpha-labelling of the top tree of the tower with v on l, v's colour low"""
    n, e = tower[-1]
    if len(tower) == 1:
        if n == 2: return [0, 1] if v == 0 else [1, 0]
        return ask("1", n, e, [(v, l)])
    col, _ = sides(n, e); k = n//2; x = v//2; ck, _ = sides(*tower[-2])
    c = l % 2                                                 # try both lifts: x on the low or the high side of the smaller tree
    f = on(tower[:-1], x, (l-c)//2)                           # colour of x low there: v gets 2f(x)+c
    if f is None: return None
    g = [0]*n
    for w in range(n):
        y = w//2; low = ck[y] == ck[x]; mine = col[w] == col[v]     # mine: the node of the pair that lies on v's side
        t = 2*f[y]+c if low else 2*k-1-c-2*f[y]
        g[w] = t if mine else 2*k-1-t
    assert g[v] == l and alpha(n, e, g, [q == col[v] for q in col]), (tower, v, l)
    return g
def join(A, x, l, B, y, fB, tower):
    s = A[0]//2; b = B[0]; fA = on(tower, x, l)
    if fA is None: return None
    f = [t if t < s else t+b for t in fA] + [s+t for t in fB]
    e = A[1] + [(p+A[0], q+A[0]) for p, q in B[1]] + [(x, y+A[0])]
    assert graceful(A[0]+b, e, f); return True
if __name__ == "__main__":
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 6; random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    ok = none = joins = 0; big = deg = 0
    for t in range(N):
        while True:
            if t % 3 == 2: n = random.choice((2, 4, 8, 10)); L = (n, [(i, i+1) for i in range(n-1)]); break
            w = "1" + "".join(random.choice("0111") for _ in range(random.randint(7, 9))) + "1"; n, e, sp = caterpillar(w)
            c, _ = sides(n, e)
            if in_U2(w) and n >= 16 and 2*sum(c) == n: L = (n, e); break
        tw = [L, over(*L)]; T = tw[1]
        for v in range(T[0]):
            for l in range(T[0]//2):
                if on(tw, v, l): ok += 1
                else: none += 1
        tw3 = tw + [over(*T)]; U = tw3[2]
        for _ in range(60):
            if on(tw3, random.randrange(U[0]), random.randrange(U[0]//2)): ok += 1
            else: none += 1
        for tower in (tw, tw3):
            A = tower[-1]; b = A[0]; deg = max(deg, max(map(len, sides(*A)[1])))
            for _ in range(5):
                m = b//2; e = [(random.randrange(max(0, i-4), i), i) for i in range(1, m)]     # graceful B of |A| nodes: a doubled random tree
                fB = None if m > 24 else ask("0", m, e, [(0, -1)])
                if m > 24:                                                                    # large: double twice
                    m //= 2; e = [(random.randrange(max(0, i-4), i), i) for i in range(1, m)]; fB = ask("0", m, e, [(0, -1)])
                n0 = m
                while fB and n0 < b:
                    n1, e1 = over(n0, e); cc = [0]*n1; seen = {0}; g = sides(n1, e1)[1]; q = [0]; plus = {0: 1}
                    for a in q:                                       # side "2f" or its complement, constant along non-matching edges
                        for d in g[a]:
                            if d not in seen: seen.add(d); q.append(d); plus[d] = -plus[a] if d//2 == a//2 else plus[a]
                    fB = [2*fB[w//2] if plus[w] > 0 else n1-1-2*fB[w//2] for w in range(n1)]; n0, e = n1, e1; assert graceful(n0, e, fB)
                if not fB: continue
                y = random.randrange(b); d = min(fB[y], b-1-fB[y]); fb = fB if fB[y] == b-1-d else [b-1-z for z in fB]
                x = random.randrange(b); s = b//2
                if join(A, x, s-1-d, (b, e), y, fb, tower): joins += 1; big = max(big, 2*b)
                else: none += 1
    print("placements ok", ok, "| joined trees ok", joins, "up to", big, "nodes | not found by the seed search", none, "| wrong 0 | most edges at a node", deg)
