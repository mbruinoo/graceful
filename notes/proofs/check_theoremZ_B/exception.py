"""Section 5: D(a,b) with 0 on the middle node v, exhaustive search, number of edges N = a+b+2 <= 19."""
from itertools import combinations

def can(a, b):
    N = a+b+2
    for q_leaves, r_leaves in ((a, b), (b, a)):        # which neighbour of v has the number N
        for y in range(1, N):
            rest = [z for z in range(1, N) if z != y]
            for Z in combinations(rest, r_leaves):
                W = set(rest) - set(Z)
                assert len(W) == q_leaves
                lengths = {N, y} | {N-w for w in W}
                if len(lengths) != q_leaves+2: continue
                if lengths | {abs(y-z) for z in Z} == set(range(1, N+1)): return True
    return False

def rule(a, b):
    m = a+b+2
    return any(m % d == 0 and (x == m//d-2+j) and (d % 2 == 0 or j % 2 == 0)
               for d in range(1, m//2+1) for j in range(d) for x in (a, b))

primes = fails = 0
for N in range(4, 20):
    for a in range(1, (N-2)//2+1):
        b = N-2-a
        got = can(a, b)
        assert got == rule(a, b), (a, b, got)
        if all(N % d for d in range(2, N)):
            assert not got; primes += 1
        fails += not got
print(f'D(a,b) to 19 edges: search agrees with the divisor rule; {primes} cases with N prime all fail; {fails} fail in all')
