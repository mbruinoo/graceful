"""Extended Skolem sequences of size n with the zero in the middle position, and the additive permutation of
[-n, n] fixing 0 that Abrham-Kotzig 1981 attach to each: existence for n <= 12."""
def rosa(n):
    L = 2*n+1; x = [None]*L; x[n] = 0
    def rec(k):
        if k == 0: return True
        for a in range(L-k):
            if x[a] is None and x[a+k] is None:
                x[a] = x[a+k] = k
                if rec(k-1): return True
                x[a] = x[a+k] = None
        return False
    return list(x) if rec(n) else None
for n in range(1, 13):
    x = rosa(n)
    if x:
        y = [0]*(2*n+1); seen = {}
        for i, v in enumerate(x):
            if v == 0: continue
            if v in seen: y[seen[v]] = v; y[i] = -v
            else: seen[v] = i
        f = list(range(-n, n+1)); z = [a+b for a, b in zip(y, f)]
        assert sorted(y) == f and sorted(z) == f and y[n] == 0
    print(n, "n mod 4 =", n % 4, "exists" if x else "none")
