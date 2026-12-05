"""Skolem's triples (r, a_r+n, b_r+n) (Skolem, Math. Scand. 6 (1958), as recalled in
O'Keefe 1961, p. 80) read as a labelling of the tree 'root, n children, two leaves
each' (S(n,1,2) in README notation): root 0, child b_r+n, leaves r and a_r+n.
Lengths: b_r+n (root edge), a_r+n and r (leaf edges), so lengths decrease away
from the root. Checked here on the classical Skolem sequences."""
from compare_classical import skolem_classical, skolem_small
from morgan import is_graceful_tree, horton_roots
for n in range(4, 42):
    if n % 4 not in (0, 1): continue
    P = skolem_classical(n) or skolem_small(n)
    E = set()
    for a, b in P:
        r = b - a
        E |= {frozenset((0, b + n)), frozenset((b + n, r)), frozenset((b + n, a + n))}
    roots, _ = horton_roots(E, 3 * n + 1)
    print(n, is_graceful_tree(E, 3 * n + 1), 0 in roots)
