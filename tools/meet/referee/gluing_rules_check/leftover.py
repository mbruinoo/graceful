"""Referee A: rule 2 applied to ANY labelling of T + two leaves (not only T's own with the leaves on m+1, m+2).
Reads the parenthesis strings that cover.cpp prints as "by none"."""
import sys
from trees import parents, labellings, is_graceful

def parse(s):
    def go(i):
        kids = []; i += 1
        while s[i] == '(':
            c, i = go(i); kids.append(c)
        return tuple(sorted(kids)), i + 1
    return go(0)[0]

def settle(T):
    """a q and a labelling of T v (2 leaves) with root leaves on q, 2q -> verified labelling of T v leg"""
    p = parents(T); n = len(p); m = n - 1; M = m + 2
    for q in range(1, M // 2 + 1):
        # the two leaves are fixed first; the nodes of T take the other numbers and lengths
        pool = [v for v in range(1, M + 1) if v not in (q, 2 * q)]
        for f in labellings(p, 0, pool, [d for d in range(1, M + 1) if d not in (q, 2 * q)]):
            E = [(i, p[i]) for i in range(1, n)] + [('a', 0), ('b', 'a')]
            F = dict(enumerate(f)); F['a'] = 2 * q; F['b'] = q
            assert is_graceful(E, F)
            return q
    return None

left = [parse(l.strip()) for l in sys.stdin if l.startswith('    ')]
bad = [T for T in left if settle(T) is None]
print(f"left over by cover.cpp: {len(left)}; still left over when rule 2 takes any labelling of T + 2 leaves: {len(bad)}")
for T in bad[:10]: print("  ", T)
