"""Morgan (MSc thesis 2001) Sec. 3.1 / 3.2: explicit Skolem pairs + added edges,
typed from the thesis tables (pp. 29-32). Check graceful tree and Horton's
condition (a root with lengths strictly decreasing away from it)."""
from morgan import is_graceful_tree, horton_roots

def fam_4k(k):
    E = [(8*k-2, 8*k-1)]
    E += [(6*k-r-2, 6*k+r-1) for r in range(1, k)]
    E += [(k-r-1, 3*k+r-2) for r in range(1, k-2)]
    E += [(1, 4*k-4), (0, 4*k-3), (k-1, 5*k-2)]
    E += [(2*k-r-1, 2*k+r-1) for r in range(1, k)]
    E += [(4*k-2, 6*k-2)]
    E += [(5*k-r-2, 7*k+r-2) for r in range(1, k)]
    E += [(2*k-1, 6*k-1)]
    E += [(0, 8*k-1), (1, 8*k-1)]
    E += [(0, 6*k+r-1) for r in range(1, k)]
    E += [(0, 7*k+r-2) for r in range(1, k)]
    E += [(2*k+r-1, 8*k-1) for r in range(1, k)]
    E += [(3*k+r-2, 8*k-1) for r in range(1, k-2)]
    E += [(k-3, 5*k-2), (2*k-4, 6*k-2), (2*k-4, 6*k-1)]
    return [frozenset(e) for e in E], 8*k

def fam_4k1(k):
    E = [(8*k, 8*k+1)]
    E += [(6*k-r-2, 6*k+r-1) for r in range(1, k-2)]
    E += [(5*k, 7*k-3), (5*k-1, 7*k-2)]
    E += [(k-r-1, 3*k+r-2) for r in range(1, k-2)]
    E += [(1, 4*k-4), (0, 4*k-3), (k-1, 5*k-2), (4*k-2, 8*k-1)]
    E += [(2*k-r-1, 2*k+r-1) for r in range(1, k)]
    E += [(5*k-r-2, 7*k+r-2) for r in range(1, k)]
    E += [(2*k-1, 6*k-1), (6*k-2, 8*k-2)]
    E += [(0, 8*k+1), (1, 8*k+1), (0, 8*k-1), (0, 8*k-2)]
    E += [(0, 7*k+r-2) for r in range(1, k)]
    E += [(0, 6*k+r+1) for r in range(1, k-2)]
    E += [(2*k+r-1, 8*k+1) for r in range(1, k)]
    E += [(3*k+r-2, 8*k+1) for r in range(1, k-2)]
    E += [(2*k-4, 6*k-1), (2*k-4, 6*k), (2*k-4, 6*k+1), (k-4, 5*k-2)]
    return [frozenset(e) for e in E], 8*k+2

for name, fam, ks in (("4k", fam_4k, range(3, 40)), ("4k+1", fam_4k1, range(4, 40))):
    for k in ks:
        E, V = fam(k)
        g = is_graceful_tree(set(E), V)
        roots, adj = horton_roots(set(E), V)
        degs = sorted((len(a) for a in adj.values()), reverse=True)[:3]
        if k < 8 or not g or not roots:
            print(f"order {name}, k={k}: V={V} graceful_tree={g} Horton roots={roots} top degrees={degs}")
