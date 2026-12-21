"""src/lastleaf/WRITEUP.md section 3: explicit final line of Y(k,2) with the last move a near-miss N (x first),
and the referee's T2 chain (A-leaves added left to right, just left of w). Own code."""
import sys
from core import *
def Ytree(k):
    E = [('c', 'u'), ('u', 'w'), ('w', 'x'), ('c', 'A'), ('c', 'B'), ('B', 'b1'), ('B', 'b2')]
    return E + [('A', 'a%d' % i) for i in range(1, k + 1)]
def final_line(k, s):
    n = k + 8; slot = {'c': 0, 'u': 1, 'w': n - 3, 'A': n - 2, 'B': n - 1, 'b1': 2, 'b2': s + 1, 'x': s}
    free = [t for t in range(3, n - 3) if t not in (s, s + 1)]; assert len(free) == k
    for i, t in enumerate(free): slot['a%d' % (i + 1)] = t
    line = [None] * n
    for v, t in slot.items(): assert line[t] is None; line[t] = v
    return line
def shadow_br(line, adj, g):
    return sorted(h - l for l, h in brackets(line, adj) if l < g <= h)
K = int(sys.argv[1]); cnt = 0
for k in range(1, K + 1):
    E = Ytree(k); adj = adj_of(E); n = k + 8
    for s in range(3, n - 4):
        fin = final_line(k, s); assert is_graceful_tree_line(fin, adj)
        pre = [v for v in fin if v not in ('x', 'b2')]; m = n - 2
        assert is_graceful_tree_line(pre, adj)
        # first half: x at gap s on w, one short
        S = shadow_br(pre, adj, s); kk = len(S); assert S == list(range(m - kk, m)) and kk == s + 1
        mid = [v for v in fin if v != 'b2']; D = m - kk - 1
        assert abs(mid.index('x') - mid.index('w')) == D and mid.index('x') == s
        L2 = sorted(h - l for l, h in brackets(mid, adj)); exp = sorted([D] + [i for i in range(1, m + 1) if i != D + 1])
        assert L2 == exp                                   # down band: D doubled, D+1 missing
        # second half: b2 at gap s+1 of mid, shadow = grown top kk plus one row-D bracket (x-w), at distance D+2 from B
        S2 = shadow_br(mid, adj, s + 1); assert S2 == sorted([D] + list(range(D + 2, m + 1)))
        assert fin.index('B') - fin.index('b2') == D + 2
        # T2 chain to pre: c-B, A, u, b1, w, then A-leaves in slot order
        order = [['c', 'B'], ['A'], ['u'], ['b1'], ['w']] + [[v] for v in pre if v.startswith('a')]
        replay_order(pre, order, adj_of([e for e in E if 'x' not in e and 'b2' not in e]))
        cnt += 1
print('Y(k,2), k = 1..%d, every s in [3, n-5]: %d final lines; all checks pass' % (K, cnt))
