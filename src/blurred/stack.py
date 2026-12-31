# Check the stacking lemma: join low/high numberings of A and B by one edge; e_T stays in [min(e_A, e_B - 1), max(e_A + 1, e_B)].
import random
def rand_piece(n):
    par = [None] + [random.randrange(i) for i in range(1, n)]
    col = [0]*n
    for i in range(1, n): col[i] = col[par[i]] ^ 1
    lo = [v for v in range(n) if col[v] == 0]; hi = [v for v in range(n) if col[v] == 1]
    random.shuffle(lo); random.shuffle(hi)
    x = [0]*n
    for k, v in enumerate(lo + hi): x[v] = k
    return par, col, x
def errs(edges, x, n):
    return [sum(abs(x[u]-x[v]) > t for u, v in edges) - (n-1-t) for t in range(n)]
for trial in range(3000):
    a, b = random.randint(2, 25), random.randint(1, 25)
    pa, ca, xa = rand_piece(a); pb, cb, xb = rand_piece(b)
    p = ca.count(0); u, v = random.randrange(a), random.randrange(b)
    if cb[v] == ca[u]: cb = [1-c for c in cb]; xb = [b-1-z for z in xb]
    x = [z if z < p else z + b for z in xa] + [p + z for z in xb]
    ea = [(i, pa[i]) for i in range(1, a)]; eb = [(i, pb[i]) for i in range(1, b)]
    E = ea + [(a+i, a+j) for i, j in eb] + [(u, a+v)]
    assert sorted(x) == list(range(a+b))
    col = ca + cb
    assert max(x[i] for i in range(a+b) if col[i] == 0) < min((x[i] for i in range(a+b) if col[i] == 1), default=a+b)
    A = errs(ea, xa, a); B = errs(eb, xb, b); T = errs(E, x, a+b)
    for t in range(a+b):
        if t >= b: assert A[t-b] <= T[t] <= A[t-b] + 1, (t, A, B, T)
        else: assert B[t] - 1 <= T[t] <= B[t], (t, A, B, T)
print("stacking lemma: 3000 random joins, all pass")
