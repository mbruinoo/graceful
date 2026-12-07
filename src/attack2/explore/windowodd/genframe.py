"""Generic structured search for mirror frames.
Input: X (list of absolute outer labels used by the 2-cycle), region size R (relative [1, R]),
holes H (relative labels taken by a gadget; must be mu-symmetric).
Core: P_mid = centred interval of n, CP(h, s) onto an X-interval [c0+1, c0+n] (all in X),
teeth = CP comb holes in the D-zone (with up to `slack` swaps), wings by DFS."""
from itertools import combinations
from wings import match

def gsearch(X, R, H, want=1, slack=1, nset=None):
    mu = lambda r: R+1-r
    t = len(X); Xs = set(X); out = []
    for n in (nset or range(1, t+1)):
        if (R-n) % 2 or (t-n) % 2: continue
        w = (t-n)//2
        lo = (R-n)//2 + 1; hi = lo+n-1
        if any(lo <= x <= hi for x in H): continue
        Dz = [r for r in range(1, lo) if r not in H]
        if len(Dz) != t+w: continue
        Dzs = set(Dz)
        for s in range(0, n+2):
            if (n+s) % 2 == 0: continue
            hh = (n+s-1)//2
            if s > hh+1: continue
            for c0 in range(min(X)-1, max(X)-n+1):
                if not all(c0+i in Xs for i in range(1, n+1)): continue
                A = lo-2-c0-n
                dlo, dhi = A+n+1-hh, A+n+1+hh
                comb = [A+n+2-s+2*j for j in range(s)]
                core = set(range(dlo, dhi+1)) - set(comb)
                if not core <= Dzs: continue
                rest = [r for r in Dz if r not in core]
                cr = [c for c in comb if c in Dzs]
                nc = [r for r in rest if r not in set(cr)]
                WX = [x for x in X if not (c0 < x <= c0+n)]
                found = False
                for drop in range(0, slack+1):
                    add = w - (len(cr) - drop)
                    if add < 0 or add > slack: continue
                    for Dr in combinations(cr, drop):
                        base = [c for c in cr if c not in Dr]
                        for Ad in combinations(nc, add):
                            G = base + list(Ad); Gs = set(G)
                            Dw = [r for r in rest if r not in Gs]
                            sol = match(G+[mu(x) for x in G], WX, Dw)
                            if sol is not None:
                                out.append(dict(n=n, w=w, s=s, h=hh, c0=c0, G=sorted(G), wing=sol, lo=lo))
                                found = True; break
                        if found: break
                    if found: break
                if found and len(out) >= want: return out
    return out
