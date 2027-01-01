"""Test trees for high.cpp. python3 hightrees.py n  (names to stderr)"""
import sys
n = int(sys.argv[1]); L = []
def legs(*a):
    p = [];
    for l in a:
        q = 0
        for _ in range(l): p.append(q); q = len(p)
    return p
def spine(k, at):                                   # path of k nodes, extra leaves at the listed nodes
    return list(range(k - 1)) + list(at)
L.append(("path", legs(n - 1)))
L.append(("end leaf moved one in", spine(n - 1, [1])))
L.append(("leaf at the middle", spine(n - 1, [(n - 1) // 2])))
L.append(("two leaves at each end", spine(n - 2, [1, n - 4])))
L.append(("legs 1,1,2,rest", legs(1, 1, 2, n - 5)))
L.append(("three equal legs", legs((n - 1) // 3, (n - 1) // 3, n - 1 - 2 * ((n - 1) // 3))))
L.append(("double broom, a third of the nodes at each end", spine(n - 2 * (n // 3), [0] * (n // 3) + [n - 2 * (n // 3) - 1] * (n // 3))))
k = (n - 10) // 3; p = []                            # three forks round one node
for i in range(3):
    q = 0
    for _ in range(k + 1 + (i < (n - 10) % 3)): p.append(q); q = len(p)
    p += [q, q]
L.append(("three forks round one node", p))
for s, p in L:
    assert len(p) == n - 1, (s, len(p))
    print(s, file=sys.stderr); print(n, *p)
