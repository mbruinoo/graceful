"""Frame F(m,t): k = 2m+1+t legs at offset m, 1 <= t <= m+1, from a solution sigma of CP(m,t).
  gadget  : m+i -> e_{t+1-i} (sum),  e_j -> m+j (difference),  e_j = 4m+1+2j   (i, j = 1..t)
  core    : m+t+i -> m+t+sigma(i) (sum), i = 1..n, n = 2m+1-t
CP(h,t): sigma permutation of [1,n] with {i+sigma(i)} = [c-h,c+h] \\ {c-t+1, c-t+3, ..., c+t-1}, c=n+1."""
def cp_target(h, t):
    n = 2*h + 1 - t; c = n + 1
    return n, set(range(c-h, c+h+1)) - set(range(c-t+1, c+t, 2))

def is_cp(h, t, sig):
    n, T = cp_target(h, t)
    return (sorted(sig) == list(range(1, n+1)) and sorted(sig.values()) == list(range(1, n+1))
            and sorted(i + s for i, s in sig.items()) == sorted(T))

def frame(m, t, sig):
    legs = []
    e = lambda j: 4*m + 1 + 2*j
    for i in range(1, t+1): legs.append((m + i + e(t+1-i), m + i))
    for j in range(1, t+1): legs.append((e(j) - (m + j), e(j)))
    n = 2*m + 1 - t
    for i in range(1, n+1): legs.append((2*(m+t) + i + sig[i], m + t + i))
    return legs

if __name__ == "__main__":
    import sys
    sys.path.insert(0, "../topblock2")
    from check import check
    from sumperm import solve
    for m in range(1, 9):
        for t in range(1, m+2):
            n, T = cp_target(m, t)
            sig = solve(n, T, 20)
            assert sig and is_cp(m, t, sig)
            legs = frame(m, t, sig)
            assert check(m, 2*m+1+t, legs) is True, (m, t)
    print("frame ok for all m<=8, 1<=t<=m+1 (solver sigma)")
