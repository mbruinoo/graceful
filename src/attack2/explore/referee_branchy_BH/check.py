# Referee checker for branchy/REPORT.md, written from the definition (section 0).
# A block at offset m: arms = list of edge lists [(parent,child),...] plus root labels.
# Valid iff arm labels are exactly m+1..m+N and all N edge lengths (root edges to hub 0
# included) are exactly m+1..m+N.
import sys
from itertools import permutations, product

def is_block(m, roots, edges):
    labels = set(roots)
    for u, v in edges:
        labels.add(u); labels.add(v)
    N = len(roots) + len(edges)
    nverts = len(roots) + len(edges)  # forest: one root edge per component
    lens = sorted(list(roots) + [abs(u - v) for u, v in edges])
    if len(labels) != N:  # repeated labels
        return False
    return sorted(labels) == list(range(m + 1, m + N + 1)) and lens == list(range(m + 1, m + N + 1))

def theorem_S(m, c, k):
    if k % 2:
        j = (k - 1) // 2; p = lambda i: (j + i) % k
    else:
        j = (k - 2) // 2; p = lambda i: 2 * j - 2 * i if i <= j else 4 * j + 3 - 2 * i
    a = m - j
    N = k * (c + 1) + a
    roots, edges = [], []
    used = set()
    for i in range(k):
        r = 2 * m + 2 + k * (c - 1) + i + p(i)
        roots.append(r); used.add(r)
        for t in range(c):
            ch = m + 1 + i + k * t
            edges.append((r, ch)); used.add(ch)
    leaves = [x for x in range(m + 1, m + N + 1) if x not in used]
    assert len(leaves) == a, (m, c, k, len(leaves), a)
    return roots + leaves, edges

def checkS():
    n = 0
    for m in range(0, 13):
        for c in range(1, 6):
            ks = [k for k in range(1, 2 * m + 2) if k % 2 == 1] + [k for k in range(2, 2 * m + 1) if k % 2 == 0]
            for k in ks:
                roots, edges = theorem_S(m, c, k)
                assert is_block(m, roots, edges), (m, c, k)
                n += 1
    print("Theorem S: all", n, "blocks valid (m<=12, c<=5, all allowed k)")

def amin_single(m, shape):
    # one arm + leaves; minimal number of leaves
    for N in range(4, 10 * m + 20):
        L = range(m + 1, m + N + 1)
        for r, x, y, z in permutations(L, 4):
            if shape == 'broom':   # r - x, x - y, x - z
                edges = [(r, x), (x, y), (x, z)]
            else:                   # chair: r - x, x - y, r - z
                edges = [(r, x), (x, y), (r, z)]
            if sorted(abs(u - v) for u, v in edges) == sorted([x, y, z]):
                leaves = [l for l in L if l not in (r, x, y, z)]
                assert is_block(m, [r] + leaves, edges)
                return N - 4, (r, x, y, z)
    return None

if __name__ == '__main__':
    checkS()
    for m in range(0, 7):
        b = amin_single(m, 'broom'); c = amin_single(m, 'chair')
        predB = 3 * m; predC = 2 * m if m % 2 == 0 else 2 * m - 1
        print(f"m={m} broom a_min={b[0]} (B1 {predB}) ex {b[1]}  chair a_min={c[0]} (C1 {predC}) ex {c[1]}")
