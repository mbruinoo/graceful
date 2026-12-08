# brute.py M : over every tree placement (graceful labelling of a tree with m edges, labels 0..m),
# m = 1..M, try the candidate moves directly and test the criteria stated in REPORT.md.
#   SUB  : subdivide an edge u-v by one new point x at gap g (edge u-v replaced by u-x, x-v).
#          checks: [S1] x inside the bracket never works; [S2] the hole criterion (outside).
#   P2   : two new points x, y at once, edges t-x, x-y (pendant path of length 2 on old vertex t).
#          'new' = the intermediate placement (x alone, edge t-x) is not graceful.
#   LL   : two new leaves at once (t1-x, t2-y), 'new' if neither single leaf alone is graceful.
# A placement is a dict length->(lo,hi).  Gap g = slot before old label g (0..m+1).
import sys, re
from itertools import product

def placements(m):
    # all graceful labellings: assign length d (d=m..1) an interval (a, a+d), keep acyclic
    par = list(range(m + 1))
    def find(x):
        while par[x] != x: x = par[x]
        return x
    out = []; cur = {}
    def rec(d):
        if d == 0: out.append(dict(cur)); return
        for a in range(0, m - d + 1):
            ra, rb = find(a), find(a + d)
            if ra == rb: continue
            par[ra] = rb; cur[d] = (a, a + d); rec(d - 1); par[ra] = ra
        cur.pop(d, None)
    rec(m)
    return out

def graceful(edges, N):   # edges list of (a,b), labels 0..N-1, N-1 edges
    s = set(abs(a - b) for a, b in edges)
    return len(s) == len(edges) == N - 1 and s == set(range(1, N))

def sh(z, gs):  # new position of old label z after inserting points at gaps gs (sorted)
    return z + sum(1 for g in gs if z >= g)

def main(M):
    for m in range(1, M + 1):
        P = placements(m)
        tot = {'sub_in': 0, 'sub_in_ok': 0, 'sub_out': 0, 'sub_out_ok': 0, 'crit_bad': 0,
               'p2': 0, 'p2_new': 0, 'll': 0, 'll_new': 0, 'leaf': 0}
        for pl in P:
            E = list(pl.values())
            # single leaves
            leafok = set()
            for g in range(m + 2):
                for t in range(m + 1):
                    ne = [(sh(a, [g]), sh(b, [g])) for a, b in E] + [(sh(t, [g]), g)]
                    if graceful(ne, m + 2): leafok.add((g, t)); tot['leaf'] += 1
            # subdivision
            for (a, b) in E:
                d = b - a
                for g in range(m + 2):
                    inside = a < g <= b
                    rest = [(sh(p, [g]), sh(q, [g])) for p, q in E if (p, q) != (a, b)]
                    ne = rest + [(sh(a, [g]), g), (g, sh(b, [g]))]
                    ok = graceful(ne, m + 2)
                    tot['sub_in' if inside else 'sub_out'] += 1
                    if ok: tot['sub_in_ok' if inside else 'sub_out_ok'] += 1
                    if not inside:
                        # hole criterion: shifted kept lengths distinct, holes = {x, x+d}
                        L = [q - p for p, q in rest]
                        holes = sorted(set(range(1, m + 2)) - set(L))
                        crit = len(set(L)) == len(L) and len(holes) == 2 and holes[1] - holes[0] == d \
                               and holes[0] == min(abs(sh(a, [g]) - g), abs(sh(b, [g]) - g))
                        if crit != ok: tot['crit_bad'] += 1
            # two points at gaps g1 <= g2 ; new positions x = g1, y = g2 + 1
            for g1 in range(m + 2):
                for g2 in range(g1, m + 2):
                    gs = [g1, g2]; X, Y = g1, g2 + 1
                    base = [(sh(p, gs), sh(q, gs)) for p, q in E]
                    # [IC2] word criterion: c_d = number of new points under bracket d, d = 1..m
                    w = ''.join(str(sum(1 for g in gs if pl[d][0] < g <= pl[d][1])) for d in range(1, m + 1))
                    Ls = [abs(p - q) for p, q in base]
                    distinct = len(set(Ls)) == m
                    pred = re.fullmatch(r'0*(1|20)*2*', w) is not None
                    tot['ic2'] = tot.get('ic2', 0) + 1
                    if pred != distinct: tot['ic2_bad'] = tot.get('ic2_bad', 0) + 1
                    if distinct:
                        a = len(w) - len(w.lstrip('0')); b = len(w) - len(w.rstrip('2'))
                        holes = sorted(set(range(1, m + 3)) - set(Ls))
                        if holes != [a + 1, m - b + 2]: tot['ic2_hbad'] = tot.get('ic2_hbad', 0) + 1
                    for t in range(m + 1):
                        T = sh(t, gs)
                        for (u, w) in ((X, Y), (Y, X)):   # t-u, u-w
                            if graceful(base + [(T, u), (u, w)], m + 3):
                                tot['p2'] += 1
                                gu = g1 if u == X else g2   # gap of u alone
                                if (gu, t) not in leafok: tot['p2_new'] += 1
                    for t1 in range(m + 1):
                        for t2 in range(m + 1):
                            if graceful(base + [(sh(t1, gs), X), (sh(t2, gs), Y)], m + 3):
                                tot['ll'] += 1
                                if (g1, t1) not in leafok and (g2, t2) not in leafok: tot['ll_new'] += 1
        print(f"m={m} placements={len(P)}", ' '.join(f"{k}={v}" for k, v in tot.items()), flush=True)

if __name__ == "__main__": main(int(sys.argv[1]))
