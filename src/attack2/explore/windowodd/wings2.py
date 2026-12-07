"""Frame W2 (odd k = 2t+1): X = [m+1, m+t] (as in family E), region [m+t+1, m+4t+2]
(relative r = label - (m+t), r in [1, 3t+2], mirror mu(r) = 3t+3-r), and one loop
z with BOTH z and 2z in the region at a mirror pair: z + 2z = 2m+5t+3 (needs m+t = 0 mod 3).
Mirror construction as in E: P mu-symmetric, alpha(mu p) = beta(p), S = mu(D);
need D, P, mu(D) to tile [1, 3t+2] minus {z_r, mu(z_r)}.
Search: core = CP(h, s) on P_mid = centred interval of n = t - 2w, X_mid = [c0+1, c0+n],
core diff interval of length 2h+1 = n+s anywhere inside the D-zone [1, t+w+1],
teeth = rest; wings matched by DFS."""
import sys
from wings import match

def frame_cases(m, t, want=3):
    out = []
    if (m+t) % 3: return out
    R = 3*t+2; zr = (2*t - m + 3)//3
    mu = lambda r: R+1-r
    X = list(range(m+1, m+t+1)); Xs = set(X)
    for w in range(0, t//2+1):              # number of teeth on each side
        n = t - 2*w
        if n < 1: continue
        Lz = t + w + 1                       # D-zone [1, Lz] holds D (t), teeth (w), hole (1)
        if not (1 <= zr <= Lz): continue
        lo_p = (R - n)//2 + 1
        if 2*lo_p + n - 1 != R + 1: continue  # P_mid centred: needs R-n even
        Pm = list(range(lo_p, lo_p+n))
        if Pm[0] <= Lz: continue
        for s in range(0, n+2):
            if (n + s) % 2 == 0: continue
            h = (n + s - 1)//2
            if s > h + 1: continue
            for c0 in range(m, m+t-n+1):
                # core: p = lo_p-1+i -> x = c0+n+1-sigma(i); diff = (lo_p-1-c0-n-1) + i + sigma(i)
                A = lo_p - 2 - c0 - n
                dlo, dhi = A + n+1-h, A + n+1+h
                if dlo < 1 or dhi > Lz: continue
                comb = [A + n + 2 - s + 2*j for j in range(s)]
                if any(not (1 <= c <= Lz) for c in comb): continue
                core_d = set(range(dlo, dhi+1)) - set(comb)
                if zr in core_d: continue
                rest = sorted(set(range(1, Lz+1)) - core_d - {zr})   # = teeth + wing diffs (3w values)
                if len(rest) != 3*w: continue
                WX = [x for x in X if not (c0 < x <= c0+n)]
                # choose teeth: w elements of rest, wings diffs = the others
                from itertools import combinations
                for G in combinations(rest, w):
                    Gs = set(G)
                    Dw = [r for r in rest if r not in Gs]
                    teeth = list(G) + [mu(g) for g in G]
                    sol = match(teeth, WX, Dw)
                    if sol is not None:
                        out.append(dict(w=w, s=s, h=h, c0=c0, G=G, wing=sol, zr=zr))
                        if len(out) >= want: return out
    return out

if __name__ == '__main__':
    m0, m1 = int(sys.argv[1]), int(sys.argv[2])
    for m in range(m0, m1+1):
        for k in range(4*m+3, 6*m+2, 2):
            t = (k-1)//2
            if (m+t) % 3: continue
            cs = frame_cases(m, t)
            print(m, k, 't', t, len(cs), [(c['w'], c['s'], c['c0'], c['G']) for c in cs], flush=True)
