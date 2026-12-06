"""Virtual rotation: O = union of t intervals (sizes a_i, gaps g_i) starting at m+1,
sigma = rotation by (n+1)/2 on the virtual order 1..n (n = k odd).  Check if the
sums o + sigma(o) are exactly the complement of O in [m+1, m+2k]."""
import sys, itertools
def check(m, sizes, gaps):
    real = []; pos = m+1
    for i, a in enumerate(sizes):
        if i: pos += gaps[i-1]
        real += list(range(pos, pos+a)); pos += a
    n = len(real); r = (n-1)//2
    if n % 2 == 0: return False
    sums = sorted(real[c] + real[(c + r + 1) % n] for c in range(n))
    comp = sorted(set(range(m+1, m+2*n+1)) - set(real))
    return sums == comp
def compositions(total, parts):
    if parts == 1:
        yield (total,); return
    for a in range(1, total-parts+2):
        for rest in compositions(total-a, parts-1): yield (a,)+rest
if __name__ == "__main__":
    t = int(sys.argv[1]); M = int(sys.argv[2]); K = int(sys.argv[3])
    for m in range(1, M+1):
        found = {}
        for n in range(2*m+1, K+1, 2):
            for sizes in compositions(n, t):
                G = n  # total gap = n
                for gaps in compositions(G, t-1) if t > 1 else [()]:
                    if check(m, sizes, gaps):
                        found.setdefault(n, []).append((sizes, gaps))
        print(m, {n: v[:3] for n, v in found.items()})
