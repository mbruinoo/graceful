"""Unified construction: a solution sigma of CP(m,s) (0 <= s <= m+1) gives top blocks at offset m with
  k = 2m+1+s legs   (lower frame, s >= 1: P = comb, core = sigma)        and
  k = 4m+2-s legs   (upper frame, s <= m: P = P_up(m, m-s), core = loops, G1 = sigma o reversal, G2 = sigma).
CP(h,s): sigma permutation of [1,n], n = 2h+1-s, {i+sigma(i)} = [c-h,c+h] minus {c-s+1, c-s+3, ..., c+s-1}, c=n+1."""
from frame import cp_target, is_cp

def legs_frame(m, t, P, f, g, sig):
    w0 = 3*m + 1 + t; L = []
    for i in range(1, t+1): L.append((m + i + w0 + f[i], m + i))            # m+i -> w0+f(i)   (sum)
    for e in P: L.append((w0 + e - (m + g[e]), w0 + e))                    # w0+e -> m+g(e)   (difference)
    for i in range(1, 2*m+2-t): L.append((2*(m+t) + i + sig[i], m + t + i)) # core               (sum)
    return L

def lower(m, s, sig):
    """k = 2m+1+s, 1 <= s <= m+1"""
    t = s
    P = set(range(m+2-t, m+1+t, 2))
    f = {i: m + t + 2 - 2*i for i in range(1, t+1)}
    g = {m - t + 2*j: j for j in range(1, t+1)}
    return legs_frame(m, t, P, f, g, sig)

def P_up(m, a):
    return set(range(1, a+1)) | set(range(a+1, 2*m+2-a, 2)) | set(range(2*m+2-a, 2*m+2))

def upper(m, s, sig):
    """k = 4m+2-s, 0 <= s <= m"""
    a = m - s; t = m + 1 + a
    P = P_up(m, a)
    f = {i: sig[t+1-i] - i + m + 1 for i in range(1, t+1)}
    g = {j + sig[j] - a - 1: j for j in range(1, t+1)}
    core = {i: i for i in range(1, 2*m+2-t)}
    return legs_frame(m, t, P, f, g, core)

def blocks_from_cp(m, s, sig):
    assert is_cp(m, s, sig)
    out = {}
    if s >= 1: out[2*m+1+s] = lower(m, s, sig)
    if s <= m: out[4*m+2-s] = upper(m, s, sig)
    return out

if __name__ == "__main__":
    import sys
    sys.path.insert(0, "../topblock2")
    from check import check
    from deal_check import replay
    from sumperm import solve
    for m in range(1, int(sys.argv[1])+1):
        got = set()
        for s in range(0, m+2):
            n, T = cp_target(m, s)
            sig = solve(n, T, 20)
            for k, L in blocks_from_cp(m, s, sig).items():
                assert check(m, k, L) is True and replay(m, L) is True, (m, s, k)
                got.add(k)
        print(m, "k covered:", sorted(got) == list(range(2*m+2, 4*m+3)), min(got), max(got), flush=True)
