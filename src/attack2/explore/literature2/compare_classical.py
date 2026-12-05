"""Compare the leaf pairings of README Thm 20.8 (Families 1, 2) and Thm 20.11
with the classical explicit sequences:
  Skolem 1957 (orders 4k, 4k+1), as quoted in Morgan's thesis (2001), p. 10,
    0-indexed positions; shifted by +1 here;
  O'Keefe, Math. Scand. 9 (1961) 80-82: hooked sequences on {1..2n-1, 2n+1},
    n = 4m+2 and n = 4m-1 (typed from the paper).
A sequence is stored as the set of pairs (a,b). 'rev' = x -> 2n+1-x (Skolem only;
reversal moves the hook, so hooked sequences are compared as they stand)."""
import sys
sys.path.insert(0, '../allJ'); sys.path.insert(0, '../m1hook')
import coord_allj, coord_m1

def skolem_classical(n):
    P = []
    if n % 4 == 0:
        k = n // 4
        if k == 1: return None
        P += [(4*k+r-1, 8*k-r-1) for r in range(0, 2*k)]
        P += [(r, 4*k-r-3) for r in range(0, k-1)]
        P += [(k+r+1, 3*k-r-2) for r in range(0, k-2)]
        P += [(2*k-1, 4*k-2), (2*k, 6*k-1), (k-1, k)]
    else:
        k = (n - 1) // 4
        if k == 1: return None
        P += [(4*k+r+1, 8*k-r+1) for r in range(0, 2*k)]
        P += [(r, 4*k-r-1) for r in range(0, k)]
        P += [(k+r+2, 3*k-r-1) for r in range(0, k-2)]
        P += [(2*k, 6*k+1), (2*k+1, 4*k), (k, k+1)]
    return frozenset((a+1, b+1) for a, b in P)

def skolem_small(n):   # Skolem's k=1 sequences as quoted by Morgan
    seq = {4: (1,1,4,2,3,2,4,3), 5: (1,1,5,2,4,2,3,5,4,3)}[n]
    pos = {}
    for i, v in enumerate(seq, 1): pos.setdefault(v, []).append(i)
    return frozenset(tuple(p) for p in pos.values())

def okeefe(n):
    P = []
    if n % 4 == 2:
        m = (n - 2) // 4
        P += [(r, 4*m+2-r) for r in range(1, 2*m+1)]
        P += [(2*m+1, 6*m+2), (4*m+2, 6*m+3), (4*m+3, 8*m+5)]
        P += [(4*m+3+r, 8*m+4-r) for r in range(1, m)]
        P += [(5*m+2+r, 7*m+3-r) for r in range(1, m)]
        P += [(7*m+3, 7*m+4)]
    else:
        m = (n + 1) // 4
        P += [(r, 4*m-1-r) for r in range(1, m)]
        P += [(m, m+1)]
        P += [(m+1+r, 3*m-r) for r in range(1, m-1)]
        P += [(2*m, 4*m-1), (4*m, 8*m-1)]
        P += [(4*m+r, 8*m-2-r) for r in range(1, 2*m-1)]
        P += [(2*m+1, 6*m-1)]
    return frozenset(P)

def valid(P, n, hooked):
    cells = sorted(x for p in P for x in p)
    want = list(range(1, 2*n)) + [2*n+1] if hooked else list(range(1, 2*n+1))
    return cells == want and sorted(b - a for a, b in P) == list(range(1, n+1))

def rev(P, n): return frozenset(tuple(sorted((2*n+1-a, 2*n+1-b))) for a, b in P)

def ours_skolem(J):
    e, f, hk = coord_allj.fam(J)
    return frozenset(tuple(sorted((h, f[h][0]))) for h in e)

def ours_hooked(J):
    e, f = coord_m1.fam(J)
    return frozenset(tuple(sorted((h, f[h]))) for h in e)

if __name__ == '__main__':
    for J in range(4, 42):
        if J % 4 in (0, 1):
            O = ours_skolem(J); C = skolem_classical(J) or skolem_small(J)
            assert valid(O, J, False), J
            cv = valid(C, J, False)
            common = len(O & C); commonr = len(O & rev(C, J))
            print(f"J={J:2d} Skolem: ours valid; classical valid={cv}; ours==classical {O==C}, "
                  f"ours==reversed {O==rev(C,J)}; shared pairs {common}/{J}, with reversed {commonr}/{J}")
        elif J >= 7 and J != 6:
            O = ours_hooked(J); C = okeefe(J)
            assert valid(O, J, True), J
            print(f"J={J:2d} hooked: ours valid; O'Keefe valid={valid(C,J,True)}; equal {O==C}; shared pairs {len(O&C)}/{J}")
