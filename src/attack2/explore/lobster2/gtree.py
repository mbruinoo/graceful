"""gtree.py -- ONE two-pointer walk from ONE vertex, for any tree.

Root the tree at a start vertex v.  A placed vertex carries the multiset of rooted subtrees it still
has to grow (canonical nested tuples).  Feeding it = choose one of those subtrees t: the new point
carries t's children.  Moves as in gwalk (Lemma 2.1): feed L = g - r or R = g + r - 1, next gap
g or g + 1.  Found walks are replayed literally with conv.insert (Lemma IC from scratch) and the
final tree compared by isomorphism.
Usage: python3 gtree.py BUDGET < file   (lines: Python edge lists, or "corona a0,a1,..")
"""
import sys, os
sys.setrecursionlimit(1000000)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gwalk as GW
import networkx as nx


def rooted(T, v, p=None):
    return tuple(sorted(rooted(T, u, v) for u in T[v] if u != p))


def size(t):
    return 1 + sum(size(c) for c in t)


def needc(t):
    return 0 if t is None else size(t) - 1


def search(root, g, r, budget):
    failed = set(); cnt = [0]

    def travel_ok(codes, g, r, left):
        L, R = g - r, g + r - 1
        lp = [x for x in range(g) if codes[x]]
        rp = [x for x in range(g, len(codes)) if codes[x]]
        ln = sum(needc(codes[x]) for x in lp); rn = sum(needc(codes[x]) for x in rp)
        def cost(ps, p):
            if not ps: return 0
            return ps[-1] - ps[0] + min(abs(p - ps[0]), abs(p - ps[-1]))
        return cost(lp, L) <= left - ln and cost(rp, R) <= left - rn

    def dfs(codes, g, r, left):
        if left == 0: return []
        cnt[0] += 1
        if cnt[0] > budget: raise GW.Timeout
        key = (codes, g, r)
        if key in failed: return None
        if not travel_ok(codes, g, r, left):
            failed.add(key); return None
        m = len(codes) - 1
        for side in 'LR':
            t = g - r if side == 'L' else g + r - 1
            if not (0 <= t <= m) or not codes[t]: continue
            for ch in sorted(set(codes[t]), key=size, reverse=True):
                rest = list(codes[t]); rest.remove(ch)
                c2 = list(codes); c2[t] = tuple(rest)
                c2 = tuple(c2[:g]) + (ch,) + tuple(c2[g:])
                for step in (0, 1):
                    g2, r2 = GW.next_state(g, r, side, step)
                    res = dfs(c2, g2, r2, left - 1)
                    if res is not None: return [(side, step, ch)] + res
        failed.add(key)
        return None
    return dfs((root,), g, r, size(root) - 1)


def replay(T, v, g, moves):
    P, lab = [], [('v', 0)]
    k = 1
    for side, step, ch in moves:
        r = GW.gap_r(P, g) if P else 1
        t = g - r if side == 'L' else g + r - 1
        P, lab, _ = GW.insert(P, lab, g, t, ('v', k)); k += 1
        g += step
    B = nx.Graph(); B.add_edges_from((lab[a], lab[b]) for a, b in P)
    assert sorted(b - a for a, b in P) == list(range(1, len(P) + 1))
    assert nx.is_isomorphic(B, T), 'not the tree'
    return P, lab


def solve(T, budget, roots=None):
    seen = set(); timed = False
    for v in (roots if roots is not None else T.nodes()):
        rt = rooted(T, v)
        if rt in seen: continue
        seen.add(rt)
        for g in (0, 1):
            try: res = search(rt, g, 1, budget)
            except GW.Timeout: timed = True; continue
            if res:
                replay(T, v, g, res)
                return 'OK', (v, g, res)
    return ('TIME' if timed else 'NONE'), None


def corona_tree(a):
    T = nx.Graph(); L = len(a)
    for j in range(L):
        if j: T.add_edge(('h', j - 1), ('h', j))
        T.add_edge(('h', j), ('hl', j))
        for i in range(a[j]):
            T.add_edge(('h', j), ('a', j, i)); T.add_edge(('a', j, i), ('al', j, i))
    return T


def fmt(moves):
    return ' '.join(s + ('+' if k else '0') + ('' if ch == () else '[%d]' % size(ch)) for s, k, ch in moves)


if __name__ == '__main__':
    import ast
    budget = int(sys.argv[1])
    for line in sys.stdin:
        line = line.strip()
        if not line: continue
        if line.startswith('corona'):
            a = [int(x) for x in line.split()[1].split(',')]; T = corona_tree(a); nm = 'corona %s' % a
        else:
            T = nx.Graph(); T.add_edges_from(ast.literal_eval(line)); nm = line[:40]
        st, info = solve(T, budget)
        print(st, nm, 'n=%d' % T.number_of_nodes(), ('root %s gap %d: %s' % (info[0], info[1], fmt(info[2]))) if info else '')
        sys.stdout.flush()
