# how much does P, or P with the two-spare set, tell apart? (rooted trees up to n nodes)
import sys, collections, common as c

def R2(t):
    """two spare: set of (free numbers, free lengths) in range m+2, as bit masks"""
    par, tw = c.parents(t); m = len(par); N = m + 2
    f = [0] * (m + 1); out = set()
    def go(i, num, ln):
        if i > m: out.add((num, ln)); return
        x = f[par[i-1]]; s = num
        if tw[i-1]: s &= ~((2 << f[tw[i-1]]) - 1)
        while s:
            y = s.bit_length() - 1; s ^= 1 << y; d = abs(y - x)
            if ln >> d & 1: f[i] = y; go(i+1, num ^ (1 << y), ln ^ (1 << d))
    full = (2 << N) - 2
    go(1, full, full)
    return frozenset(out)

nmax = int(sys.argv[1])
for n in range(2, nmax + 1):
    T = c.trees(n); G = c.grids(T)
    byP = collections.defaultdict(list)
    for t, g in zip(T, G): byP[g].append(t)
    two = collections.Counter((g, R2(t)) for t, g in zip(T, G))
    print(f"n={n} rooted trees {len(T)}, different P {len(byP)}, largest class {max(map(len, byP.values()))}, "
          f"different (P, two-spare set) {len(two)}", flush=True)
