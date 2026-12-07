"""Mirror frame, odd k = 2t+1, loop z inside X range: X = [m+1, m+t+2] minus {z, 2z}.
Core = CP(h, u) on an X-interval [c0+1, c0+n] (n = t-2u, h = (t-u-1)/2),
P = G u [t+u+1, 2t-u] u mu(G), G = the CP comb seen in diff coordinates.
Remaining: 'wing' matching of the 2u teeth G u mu(G) onto X minus the core interval,
with differences exactly [1, t+u] minus the core diff interval.  Search all (z, u, c0)."""
import sys

def wing_cases(m, t):
    out = []
    Xr = range(m+1, m+t+3)
    for z in range(m+1, (m+t+2)//2 + 1):
        X = [x for x in Xr if x not in (z, 2*z)]
        for u in range(0, t//2 + 1):
            n = t - 2*u
            if (t - u) % 2 == 0 or n < 1: continue
            h = (t - u - 1)//2
            if u > h + 1: continue
            Xs = set(X)
            for c0 in range(m, m+t+3-n):
                if not all(c0+i in Xs for i in range(1, n+1)): continue
                A = t + u - c0 - n - 1
                lo, hi = A + n + 1 - h, A + n + 1 + h
                if lo < 1 or hi > t + u: continue
                G = [A + n + 2 - u + 2*j for j in range(u)]
                Rw = sorted(set(range(1, t+u+1)) - set(range(lo, hi+1)))
                WX = [x for x in X if not (c0 < x <= c0+n)]
                teeth = G + [3*t+1-g for g in G]
                sol = match(teeth, WX, Rw)
                if sol is not None:
                    out.append((z, u, c0, lo, hi, sol))
    return out

def match(teeth, WX, Rw):
    if len(set(teeth)) != len(teeth): return None
    R = set(Rw); used = set(); usedx = set(); res = {}
    teeth = sorted(teeth)
    def rec(i):
        if i == len(teeth): return True
        p = teeth[i]
        for x in WX:
            if x in usedx: continue
            d = p - x
            if d in R and d not in used:
                used.add(d); usedx.add(x); res[p] = x
                if rec(i+1): return True
                used.discard(d); usedx.discard(x); del res[p]
        return False
    return dict(res) if rec(0) else None

if __name__ == '__main__':
    m0, m1 = int(sys.argv[1]), int(sys.argv[2])
    for m in range(m0, m1+1):
        for k in range(4*m+3, 6*m+2, 2):
            t = (k-1)//2
            cs = wing_cases(m, t)
            print(m, k, len(cs), [(z, u, c0) for z, u, c0, *_ in cs][:12], flush=True)
