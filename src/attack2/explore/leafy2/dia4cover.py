# Coverage of the diameter-4 leapfrog theorem: trees "centre with b >= 1 leaves, k >= 3 arms (k = 2 is a caterpillar) with s_i >= 1 leaves"
# (diameter exactly 4), counted up to isomorphism by n; covered if some arm order meets b + k >= 2M + 1.
import itertools, sys
from dia4conv import plan
def parts(total, k, mx):  # non-increasing k-tuples of positive ints summing to total
    if k == 0:
        if total == 0: yield ()
        return
    for f in range(min(mx, total - (k - 1)), 0, -1):
        for rest in parts(total - f, k - 1, f): yield (f,) + rest
for n in range(7, int(sys.argv[1]) + 1):
    tot = cov = cov2 = 0; ex = ex2 = None
    for k in range(3, n):
        for b in range(1, n):
            rest = n - 1 - k - b
            if rest < k: continue
            for s in parts(rest, k, rest):
                tot += 1
                ok = any(plan(b, list(p)) for p in set(itertools.permutations(s)))
                ok2 = ok or any(plan(b, list(p)) for j in range(k) for p in set(itertools.permutations(s[:j] + s[j+1:])))
                cov2 += ok2
                if not ok2 and ex2 is None: ex2 = (b, s)
                cov += ok
                if not ok and (ex is None): ex = (b, s)
    print(f'n={n}: leafy diameter-4 trees {tot}, covered by Thm D {cov}, with one arm appended by end insertions {cov2}; first uncovered {ex2}')
