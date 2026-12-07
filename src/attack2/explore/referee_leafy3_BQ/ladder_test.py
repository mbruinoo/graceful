"""BQ: test the Ladder lemma on ALL graceful placements (labelled graceful trees) with <= N vertices.
Everything is checked from the definition (insert a point, attach to a vertex, test that the
m+1 bracket lengths are exactly 1..m+1); Lemma IC / Lemma C are not used as oracles.
"""
import sys, itertools
N = int(sys.argv[1]) if len(sys.argv) > 1 else 9
XMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 5

def placements(m):
    """all edge sets {[x,x+l]: l=1..m} forming a tree on labels 0..m (DFS from longest length)."""
    out = []
    def rec(l, edges, parent):
        if l == 0:
            out.append(tuple(sorted(edges))); return
        for x in range(0, m - l + 1):
            a, b = x, x + l
            ra = a
            while parent[ra] != ra: ra = parent[ra]
            rb = b
            while parent[rb] != rb: rb = parent[rb]
            if ra == rb: continue
            p2 = parent[:]; p2[ra] = rb
            rec(l - 1, edges + [(a, b)], p2)
    rec(m, [], list(range(m + 1)))
    return out

def graceful(edges, m):
    return sorted(b - a for a, b in edges) == list(range(1, m + 1))

def insert(edges, gap, target):
    """insert new point at gap, attach to old label target. returns (new edges, new label of target)."""
    sh = lambda x: x + 1 if x >= gap else x
    ne = [(sh(a), sh(b)) for a, b in edges]
    t = sh(target)
    ne.append((min(gap, t), max(gap, t)))
    return ne, t

def valid_targets(edges, m, gap):
    """by definition: {target label: new length} for every vertex that can take a new leaf at gap."""
    res = {}
    for t in range(m + 1):
        ne, t2 = insert(edges, gap, t)
        if graceful(ne, m + 1):
            res[t] = abs(t2 - gap)
    return res

stats = dict(placements=0, usable_gaps=0, a_checks=0, b_checks=0, fails=0, ends=0)
fails = []
for n in range(2, N + 1):
    m = n - 1
    P = placements(m)
    stats['placements'] += len(P)
    print(f"n={n}: {len(P)} graceful placements", flush=True)
    for E in P:
        E = list(E)
        assert graceful(E, m)
        for g in range(0, m + 2):
            V = valid_targets(E, m, g)
            if not V: continue
            rs = set(V.values()); assert len(rs) == 1, (E, g, V)
            r = rs.pop()
            stats['usable_gaps'] += 1
            if g in (0, m + 1): stats['ends'] += 1
            # a^x : feed left receiver g-r
            if g - r >= 0:
                cur, mm = E, m
                for x in range(1, XMAX + 1):
                    cur, _ = insert(cur, g, g - r); mm += 1
                    if not graceful(cur, mm):
                        fails.append(('a-feed invalid', E, g, r, x)); stats['fails'] += 1; break
                    for i in range(0, x + 1):
                        W = valid_targets(cur, mm, g + i)
                        exp = {g - r: r + i}
                        rt = g + r + 2 * i - 1
                        if rt <= mm: exp[rt] = r + i
                        stats['a_checks'] += 1
                        if W != exp:
                            fails.append(('a-ladder', E, g, r, x, i, W, exp)); stats['fails'] += 1
            # b^y : feed right receiver g+r-1
            if g + r - 1 <= m:
                cur, mm = E, m
                G, T = g, g + r - 1
                for y in range(1, XMAX + 1):
                    cur, T = insert(cur, G, T); G += 1; mm += 1
                    if not graceful(cur, mm):
                        fails.append(('b-feed invalid', E, g, r, y)); stats['fails'] += 1; break
                    for i in range(0, y + 1):
                        W = valid_targets(cur, mm, g + y - i)
                        exp = {g + r - 1 + y: r + i}
                        lt = g + y - r - 2 * i
                        if lt >= 0: exp[lt] = r + i
                        stats['b_checks'] += 1
                        if W != exp:
                            fails.append(('b-ladder', E, g, r, y, i, W, exp)); stats['fails'] += 1
print(stats)
for f in fails[:10]: print(f)
print("RESULT:", "NO COUNTEREXAMPLE" if not fails else "FAILURES")
