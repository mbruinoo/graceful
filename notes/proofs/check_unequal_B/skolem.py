"""Skolem's pairs: 1..2n split into pairs with differences 1..n (n = 0, 1 mod 4).  Formulas as printed in unequal_B.md, tested here."""
def skolem(n):
    s = n//4
    if n == 1: return [(1, 2)]
    if n == 4: return [(1, 2), (5, 7), (3, 6), (4, 8)]
    if n == 5: return [(1, 2), (7, 9), (3, 6), (4, 8), (5, 10)]
    if n % 4 == 0:
        return [(4*s+r-1, 8*s-r+1) for r in range(1, 2*s+1)]+[(r, 4*s-r-1) for r in range(1, s-1)]+[(s+r+1, 3*s-r) for r in range(1, s-1)]+[(s-1, 3*s), (s, s+1), (2*s, 4*s-1), (2*s+1, 6*s)]
    assert n % 4 == 1
    return [(4*s+r+1, 8*s-r+3) for r in range(1, 2*s+1)]+[(r, 4*s-r+1) for r in range(1, s+1)]+[(s+r+2, 3*s-r+1) for r in range(1, s-1)]+[(s+1, s+2), (2*s+1, 6*s+2), (2*s+2, 4*s+1)]
def right(n):
    S = skolem(n); return sorted(b-a for a, b in S) == list(range(1, n+1)) and sorted(x for p in S for x in p) == list(range(1, 2*n+1))
if __name__ == '__main__':
    assert all(right(n) for n in range(1, 2000) if n % 4 < 2); assert all(((3**k-1)//2) % 4 < 2 for k in range(1, 200))
    print('Skolem pairs: formulas right for all n = 0, 1 mod 4 up to 2000; (3^k-1)/2 is always of that kind (k < 200)')
