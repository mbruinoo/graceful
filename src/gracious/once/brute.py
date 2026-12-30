# second program (plain brute force) for n <= 9: properties C, D, E and the ratio failures at prime n + 1
import itertools
from trees import trees
def labellings(t, N):
    n = len(t); col = [0]
    for i in range(1, n): col.append(1 - col[t[i]])
    for f in itertools.permutations(range(N), n):
        if f[0]: continue                      # shift: node 0 is numbered 0
        d = [((f[i] - f[t[i]]) if col[i] else (f[t[i]] - f[i])) % N for i in range(1, n)]
        if 0 in d or len(set(d)) < n - 1: continue
        a = (set(range(N)) - set(f)).pop(); l = (set(range(1, N)) - set(d)).pop()
        yield f, col, a, l
for n in range(3, 10):
    N = n + 1; prime = all(N % q for q in range(2, N)); failC = failD = failE = 0; minus = other = 0
    for t in trees(n):
        C = set(); D = set(); E = set(); B = set()
        for f, col, a, l in labellings(t, N):
            C.add(l)
            for p in range(n):
                x = (a - f[p]) % N
                if col[p]: x = -x % N          # orient so that p counts as lower
                D.add((p, x)); E.add((p, l)); B.add((p, x, l))
        failC += N - 1 - len(C); failD += n * (N - 1) - len(D); failE += n * (N - 1) - len(E)
        if prime:
            deg = [sum(t[i] == p for i in range(1, n)) + (p > 0) for p in range(n)]
            for p in range(n):
                for r in range(1, N):
                    if not any((p, x, r * x % N) in B for x in range(1, N)):
                        if r == N - 1: minus += 1
                        elif deg[p] != n - 1: other += 1
    print(n, 'C', failC, 'D', failD, 'E', failE, *(('ratio -1:', minus, 'other:', other) if prime else ()), flush=True)
