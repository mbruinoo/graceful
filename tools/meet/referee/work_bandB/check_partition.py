# Partition as a sufficient state: green nodes of one row with the same slot partition have identical coloured subtrees.
import sys
def subtree(m, k, par):
    # colour string of all descendants (rows k+1..m-1), breadth-first per row, of a green node with union-find array par
    out = []
    level = [(par, 'G')]
    for r in range(k + 1, m):
        d = m - r; nxt = []
        for p, col in level:
            for a in range(r):
                if col != 'G': nxt.append((p, 'K')); continue
                q = p[:]
                def f(x):
                    while q[x] != x: x = q[x]
                    return x
                ra, rb = f(a), f(a + d)
                if ra == rb: nxt.append((q, 'R'))
                else: q[ra] = rb; nxt.append((q, 'G'))
        level = nxt
        out.append(''.join(c for _, c in level))
    return '|'.join(out)
def partition(p):
    def f(x):
        while p[x] != x: x = p[x]
        return x
    groups = {}
    for x in range(len(p)): groups.setdefault(f(x), []).append(x)
    return tuple(sorted(tuple(g) for g in groups.values()))
for m in range(4, int(sys.argv[1]) + 1):
    level = [(list(range(m)), 'G')]
    bad = 0; checked = 0; nstates = []
    for k in range(1, m - 1):
        d = m - k; nxt = []
        for p, col in level:
            for a in range(k):
                if col != 'G': nxt.append((p, 'K')); continue
                q = p[:]
                def f(x):
                    while q[x] != x: x = q[x]
                    return x
                ra, rb = f(a), f(a + d)
                if ra == rb: nxt.append((q, 'R'))
                else: q[ra] = rb; nxt.append((q, 'G'))
        level = nxt
        sig = {}
        for q, col in level:
            if col != 'G': continue
            P = partition(q); s = subtree(m, k, q); checked += 1
            if P in sig and sig[P] != s: bad += 1
            sig.setdefault(P, s)
        # distinct partitions with distinct subtrees (minimality, informational)
        nstates.append((len(sig), len(set(sig.values()))))
    print('m', m, 'green nodes checked', checked, 'conflicts', bad, 'states/distinct-subtrees per row', nstates)
