"""Bahls-Lake-Wertheim, Involve 3 (2010) 241-247, Theorem 1 labelling (l odd,
all legs of length m, so l1 = 0, n = l*m), typed from the paper. Check graceful
and Horton's condition (some root with lengths strictly decreasing away)."""
from morgan import is_graceful_tree, horton_roots
def blw(l, m):
    n = l * m; lab = {('c',): 0}; E = []
    for i in range(1, l + 1):
        prev = ('c',)
        for j in range(1, m + 1):
            if i % 2 and j % 2: v = n - (i - 1)//2 - (j - 1)*l//2
            elif i % 2 == 0 and j % 2 == 0: v = n - (l - 1)//2 - i//2 - (j - 2)*l//2
            elif i % 2 == 0: v = i//2 + (j - 1)*l//2
            else: v = (l - 1)//2 + (i + 1)//2 + (j - 2)*l//2
            lab[(i, j)] = v; E.append(frozenset((lab[prev], v))); prev = (i, j)
    return set(E), n + 1, lab
for m in (2, 3, 4):
    for l in range(3, 26, 2):
        E, V, lab = blw(l, m)
        g = is_graceful_tree(E, V); roots, _ = horton_roots(E, V)
        print(f"legs l={l}, length m={m}: graceful={g}, Horton roots={roots}")
