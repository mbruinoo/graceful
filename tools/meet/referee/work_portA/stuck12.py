"""Trees on 12 dots with no chain of graceful single inserts from one edge (FINDINGS row 33's four), found with own
code, and the referee's test of 'ours does not imply his' (src/defect/WRITEUP.md 1.4)."""
import sys
sys.setrecursionlimit(10000)
from lemma_brute import graceful_lines
def canon(m, edges):
    adj = [[] for _ in range(m)]
    for a, b in edges: adj[a].append(b); adj[b].append(a)
    # centres
    deg = [len(x) for x in adj]; leaves = [v for v in range(m) if deg[v] <= 1]; rem = m; layer = leaves
    while rem > 2:
        rem -= len(layer); nxt = []
        for v in layer:
            for u in adj[v]:
                deg[u] -= 1
                if deg[u] == 1: nxt.append(u)
        layer = nxt
    def enc(v, p):
        return '(' + ''.join(sorted(enc(u, v) for u in adj[v] if u != p)) + ')'
    return min(enc(c, -1) for c in layer)
def t2_children(m, starts):
    """starts[d-1] = left slot of the bracket of length d; yields graceful single inserts (T2)"""
    br = [(starts[d - 1], starts[d - 1] + d) for d in range(1, m)]
    for g in range(m + 1):
        S = sorted(h - l for l, h in br if l < g <= h); k = len(S)
        if S != list(range(m - k, m)): continue
        d = m - k
        for p in (g - d, g + d - 1):
            if 0 <= p < m:
                sh = lambda s: s + 1 if s >= g else s
                nb = [(sh(l), sh(h)) for l, h in br]; pp = sh(p); nb.append((min(g, pp), max(g, pp)))
                nb.sort(key=lambda e: e[1] - e[0]); yield tuple(l for l, h in nb)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 12
level = {(0,)}
for m in range(2, N):
    nxt = set()
    for s in level: nxt.update(t2_children(m, s))
    level = nxt; print('chain-built lines on', m + 1, 'dots:', len(level), flush=True)
reach = {canon(N, [(a, a + d + 1) for d, a in enumerate(s)]) for s in level}
alltrees = {}
for E in graceful_lines(N): alltrees.setdefault(canon(N, E), E)
stuck = [c for c in alltrees if c not in reach]
print('trees on %d dots: %d; with a chain: %d; without: %d' % (N, len(alltrees), len(reach), len(stuck)))
import json; json.dump({c: alltrees[c] for c in stuck}, open('stuck%d.json' % N, 'w'))
for c in stuck: print(' ', alltrees[c])
