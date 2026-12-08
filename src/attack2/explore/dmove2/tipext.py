# tipext.py : for the three-block labelling L(a,b,b+1) (dmove/spiderrule.py), list which leg tips can take a new
# leaf by one single-leaf insertion (Lemma IC from the definition: insert point at gap g, shift, new edge, all lengths
# 1..m+1 once), and greedily try to extend a chosen leg k times.
import sys; sys.path.insert(0, '../dmove')
from spiderrule import labelling, edges_of

def L_moves(E, m, tip):
    """all single insertions hanging a new leaf on vertex labelled tip: returns list of (g, newE)"""
    out = []
    for g in range(m + 2):
        sh = lambda z: z + (z >= g)
        E2 = [(sh(x), sh(y)) for x, y in E]
        t = sh(tip); E2.append((t, g))
        if sorted(abs(x - y) for x, y in E2) == list(range(1, m + 2)): out.append((g, E2))
    return out

def legs_from(E, cen):
    adj = {}
    for x, y in E: adj.setdefault(x, []).append(y); adj.setdefault(y, []).append(x)
    legs = []
    for w in adj[cen]:
        L = [w]; prev = cen
        while len(adj[L[-1]]) == 2: nx = [z for z in adj[L[-1]] if z != prev][0]; prev = L[-1]; L.append(nx)
        legs.append(L)
    return legs

if __name__ == '__main__':
    a, b, leg, k = map(int, sys.argv[1:5])     # extend leg index leg (0 = A, 1 = B, 2 = C) k times, greedy (first gap)
    C, legs = labelling(a, b, b + 1); m = a + 2 * b + 1
    E = edges_of(C, legs); tips = [L[-1] for L in legs]
    print('tips', tips, 'm', m)
    for j in range(3): print(' leg', j, 'tip', tips[j], 'gaps', [g for g, _ in L_moves(E, m, tips[j])])
    # greedy depth-first over gap choices for extending leg `leg` k times
    def dfs(E, m, tip, k):
        if k == 0: return []
        for g, E2 in L_moves(E, m, tip):
            r = dfs(E2, m + 1, g, k - 1)
            if r is not None: return [g] + r
        return None
    print(' extend leg', leg, k, 'times:', dfs(E, m, tips[leg], k))
