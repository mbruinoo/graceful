"""Brute force test of the port lemma and the two-port lemma (families2 WRITEUP section 1) on every graceful line
with m <= M dots: every hub, every port; every ordered pair of distinct hubs, every pair of ports in the stated
position; every word of length <= W."""
import sys, itertools
from core import *
def graceful_lines(m):
    """all graceful lines on m dots: dots named by slot 0..m-1, edges (s, s+d)"""
    par = list(range(m))
    def find(x):
        while par[x] != x: x = par[x]
        return x
    out = []
    def rec(d, edges):
        if d == 0: out.append(list(edges)); return
        for s in range(0, m - d):
            a, b = find(s), find(s + d)
            if a == b: continue
            par[a] = b; edges.append((s, s + d)); rec(d - 1, edges); edges.pop(); par[a] = a
    rec(m - 1, [])
    return out
if __name__ == '__main__':
    M = int(sys.argv[1]); W = int(sys.argv[2])
    words = [''.join(w) for n in range(1, W + 1) for w in itertools.product('xy', repeat=n)]
    stats = dict(lines=0, portlemma=0, pairs=0, pairs_fail=0, nonpos_pairs=0, nonpos_ok=0)
    for m in range(2, M + 1):
        for edges in graceful_lines(m):
            stats['lines'] += 1
            line = ['v%d' % s for s in range(m)]
            E = [('v%d' % a, 'v%d' % b) for a, b in edges]; adj = adj_of(E)
            P = {h: ports(line, adj, h) for h in line}
            # port lemma: every port takes 4 leaves in a row via the tracked gap
            for h in line:
                for g in P[h]:
                    ln = line; ad = adj_of(E); gg = g
                    for i in range(4):
                        assert is_port(ln, ad, gg, h), ('port lemma', m, edges, h, g, i)
                        hs = ln.index(h); v = 'n%d' % i
                        ln = ln[:gg] + [v] + ln[gg:]; ad.setdefault(h, set()).add(v); ad[v] = {h}
                        gg = gg if gg <= hs else gg + 1
                        assert is_graceful_tree_line(ln, ad)
                    stats['portlemma'] += 1
            for hA in line:
                for hB in line:
                    if hA == hB: continue
                    ren = {hA: 'A', hB: 'B'}
                    l2 = [ren.get(v, v) for v in line]; E2 = [(ren.get(u, u), ren.get(v, v)) for u, v in E]; ad2 = adj_of(E2)
                    for ga in P[hA]:
                        for gb in P[hB]:
                            pos = two_port_position(l2, ad2, ga, gb)
                            ok = all(grow_tracked(l2, E2, wd, ga, gb) is not None for wd in words)
                            if pos:
                                stats['pairs'] += 1
                                if not ok: stats['pairs_fail'] += 1; print('FAIL', m, edges, hA, hB, ga, gb)
                            elif ga != gb:
                                stats['nonpos_pairs'] += 1; stats['nonpos_ok'] += ok
    print(stats)
