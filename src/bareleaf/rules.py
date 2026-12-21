# rules.py FILE: rules that pick the leaf y to add last from (T, v) alone, scored on the output of `step`. A rule dies (strict) if some tied choice
# of y has no universal step, and (loose) if every tied choice has none. (T, v) with j >= 2 spares that is not a star.
import sys, collections
from rules_lib import parse
def feats(P, y):
    n = len(P); ch = [[] for _ in P]; [ch[p].append(i) for i, p in enumerate(P) if p >= 0]; sz = [1] * n; ht = [0] * n
    for i in range(n - 1, 0, -1): sz[P[i]] += sz[i]; ht[P[i]] = max(ht[P[i]], ht[i] + 1)
    path = [y]
    while P[path[-1]] >= 0: path.append(P[path[-1]])
    w = P[y]; d = len(path) - 1; top = path[-2]; down = path[::-1][1:]
    lv = sum(not ch[c] for c in ch[w]); case = 'A' if len(ch[w]) == 1 else 'C' if lv > 1 else 'B'
    order = lambda f: tuple(f(c) for c in down)
    return dict(d=d, lv=lv, kids=len(ch[w]), br=sz[top], ht=ht[top], case='BCA'.index(case), heavy=order(lambda c: -sz[c]), light=order(lambda c: sz[c]), tall=order(lambda c: -ht[c]), short=order(lambda c: ht[c]), nb=len(ch[top]))
R = {'deepest leaf': lambda f: -f['d'], 'nearest to v': lambda f: f['d'], 'parent with most leaves': lambda f: -f['lv'], 'parent with fewest leaves': lambda f: f['lv'], 'parent with most children': lambda f: -f['kids'], 'parent with fewest children': lambda f: f['kids'],
 'heaviest branch at v': lambda f: -f['br'], 'lightest branch at v': lambda f: f['br'], 'walk down the heaviest child each time': lambda f: f['heavy'], 'walk down the lightest child each time': lambda f: f['light'], 'walk down the tallest child each time': lambda f: f['tall'],
 'case B if any, then C, then A': lambda f: f['case'], 'case B, else parent with most leaves': lambda f: (f['case'] != 0, -f['lv']), 'case B, else parent with fewest leaves': lambda f: (f['case'] != 0, f['lv']), 'case B, else deepest': lambda f: (f['case'] != 0, -f['d']), 'case B, else nearest': lambda f: (f['case'] != 0, f['d']),
 'case B, else heaviest walk': lambda f: (f['case'] != 0, f['heavy']), 'case B, else lightest walk': lambda f: (f['case'] != 0, f['light']), 'most leaves on parent, then deepest': lambda f: (-f['lv'], -f['d']), 'deepest, then most leaves': lambda f: (-f['d'], -f['lv']), 'most leaves on parent, then nearest': lambda f: (-f['lv'], f['d'])}
need = int(sys.argv[2]) if len(sys.argv) > 2 else 7; T = collections.defaultdict(list)
for l in open(sys.argv[1]):
    m, t, j, c, f, _ = l.split(); T[int(m), t.replace('[', '(').replace(']', ')')].append((t, int(f) & need))
# the same (T, v) can appear with different child orders once unmarked: key by a canonical string
def canon(t):
    P, _ = parse(t); ch = [[] for _ in P]; [ch[p].append(i) for i, p in enumerate(P) if p >= 0]
    def s(i): return '(' + ''.join(sorted((s(c) for c in ch[i]), reverse=True)) + ')'
    return s(0)
G = collections.defaultdict(list)
for (m, _), L in T.items():
    for t, f in L: G[m, canon(t)].append((t, f))
print('rooted trees', len(G), 'with a failing leaf', sum(any(not f for _, f in L) for L in G.values()), 'with every leaf failing', sum(all(not f for _, f in L) for L in G.values()))
badT = {k: L for k, L in G.items() if any(not f for _, f in L)}
for name, r in R.items():
    st, lo = [], []
    for (m, t), L in sorted(badT.items()):
        sc = [(r(feats(*parse(s))), f) for s, f in L]; b = min(x for x, _ in sc); c = [f for x, f in sc if x == b]
        if not all(c): st.append((m, next(s for (s, f), (x, _) in zip(L, sc) if x == b and not f)))
        if not any(c): lo.append((m, t))
    print(f'{name:42s} strict fails {len(st):3d}  loose fails {len(lo):3d}   ', *(st[0] if st else ['-']), ' | ', *(lo[0] if lo else ['-']))
for (m, t), L in sorted(badT.items()):
    if len(sys.argv) < 3: print('  ', m, t, ' '.join(s + ('+' if f else '-') for s, f in L))
