"""Distance from (alpha, beta) to H (mean squares), exact."""
def spread(a):
    """min over c of mean ||a_i-c||^2, exactly: cut the sorted circle at each gap."""
    a = sorted(x % 1 for x in a); n = len(a); best = 9
    s = sum(a); q = sum(x*x for x in a)
    for i in range(n):
        best = min(best, q/n-(s/n)**2)
        s += 1; q += 2*a[i]+1
    return max(best, 0)
def dist2(k, d, al, be, mus=None):
    return min(spread([al[y]+d*mu*y/k for y in range(k)])+spread([be[e]-mu*e/k for e in range(k)])
               for mu in (range(k) if mus is None else mus))
