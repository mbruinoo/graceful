# The small blocks, by exhaustive backtracking (own search, no labeller): U = a bare node u then 0, 1 or 2 deep letters.
from common import *

def alphas(w, uplace):
    """all (depth of the last spine node) over alpha-labellings of word w with its first node on uplace"""
    t = Tree(); st = t.stretch(w); col = t.colour(); n = t.n
    adj = [[] for _ in range(n)]
    for a, b in t.ed: adj[a].append(b); adj[b].append(a)
    size = [col.count(0), col.count(1)]; u = 0; x = st[-1][1][0]
    if not 0 <= uplace < size[0]: return set()
    order = [u]; par = {u: None}
    for a in order:
        for b in adj[a]:
            if b not in par: par[b] = a; order.append(b)
    # spine node x early, so that each value of its place is decided once
    pl = [None] * n; used = [[False] * size[0], [False] * size[1]]; sums = [False] * (n - 1); found = set()
    pl[u] = uplace; used[0][uplace] = True
    def go(i):
        if i == n: found.add(size[col[x]] - 1 - pl[x]); return
        v = order[i]; c = col[v]
        if pl[x] is not None and size[col[x]] - 1 - pl[x] in found: return
        for k in range(size[c]):
            if used[c][k]: continue
            s = k + pl[par[v]]
            if s > n - 2 or sums[s]: continue
            used[c][k] = True; sums[s] = True; pl[v] = k
            go(i + 1)
            used[c][k] = False; sums[s] = False; pl[v] = None
    go(1)
    return found

if __name__ == '__main__':
    L = 'dgij'; bad = 0
    for a in L:
        r = {p: sorted(alphas('0' + a, p)) for p in range(sides('0' + a)[0])}
        print('u+' + a, len(Block(Tree().stretch('0' + a)).nodes), 'nodes; u place -> depths of x:', r)
        if a in 'ij': bad += any(r.values())
        else: bad += not (0 in r.get(2, []) and {'d': 1, 'g': 2}[a] in r.get(0, []) and not r.get(1))
    for p, miss in ((3, []), (4, ['id'])):
        tab = {a + b: sorted(alphas('0' + a + b, p)) for a in L for b in L}
        print(f'u on place {p}: least depth of x per pair', {k: (v[0] if v else None) for k, v in tab.items()})
        bad += sorted(k for k, v in tab.items() if not v) != miss
    print('small blocks:', 'all as stated' if not bad else f'{bad} FACTS FAIL')
    raise SystemExit(1 if bad else 0)
