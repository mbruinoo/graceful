"""Builds the blocks of Theorem F (REPORT.md) and checks them from the definition.  usage: build.py mmax"""
import sys
def perm_sums(n, target):
    """a permutation p of 0..n-1 with {i + p(i)} == target (a set of n integers), by backtracking"""
    target = set(target); p = [None]*n; used = [False]*n
    def rec(i, left):
        if i == n: return True
        for v in range(n):
            if not used[v] and i+v in left:
                used[v] = True; p[i] = v
                if rec(i+1, left - {i+v}): return True
                used[v] = False
        return False
    assert rec(0, frozenset(target)), (n, sorted(target)); return p
def block(m, a, b):
    """legs (f, s) and leaves for offset m; needs 2a+b >= 2m+1 (b odd) or 2m+2 (b even), b <= 2m+1"""
    j = (b-1)//2; a0 = m - j
    if b % 2: sums = range(j, 3*j+1)                                # b = 2j+1: all of [j, 3j]
    else:     sums = [x for x in range(j, 3*j+3) if x != 2*j+1]     # b = 2j+2: [j, 3j+2] minus {2j+1}
    p = perm_sums(b, sums)
    legs = [(2*m+2+i+p[i], m+1+i) for i in range(b)]
    top = m + a0 + 2*b; used = {x for l in legs for x in l}
    leaves = [x for x in range(m+1, top+1) if x not in used] + list(range(top+1, top+1+(a-a0)))
    return legs, leaves
def check(m, a, b, legs, leaves):
    N = a + 2*b; labels = sorted([x for l in legs for x in l] + leaves); lengths = sorted([f for f, s in legs] + [abs(f-s) for f, s in legs] + leaves)
    assert len(leaves) == a and len(legs) == b
    assert labels == list(range(m+1, m+N+1)) == lengths, (m, a, b)
    assert all(abs(f-s) < f for f, s in legs)
M = int(sys.argv[1]); cnt = 0
for m in range(1, M+1):
    for b in range(1, 2*m+2):
        amin = m - (b-1)//2
        for a in range(amin, amin+3):
            if b % 2 == 0 and b == 2*m + 2: continue
            legs, leaves = block(m, a, b); check(m, a, b, legs, leaves); cnt += 1
print("blocks built and checked:", cnt)
legs, leaves = block(3, 2, 3); print("example m=3, a=2, b=3: legs", legs, "leaves", leaves)
legs, leaves = block(3, 3, 2); print("example m=3, a=3, b=2: legs", legs, "leaves", leaves)
