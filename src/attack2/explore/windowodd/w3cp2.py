"""Frame W3, structured search: teeth = the CP comb positions not taken by gadget labels,
wing diffs = everything else in the D-zone.  Scans gadget (ar, br), core size, CP(h, s), c0."""
import sys
from wings import match
from w3cp import gadget

def search(m, t, want=1, verbose=False, arset=None):
    R = 3*t+6; mu = lambda r: R+1-r
    X = list(range(m+1, m+t+1)); out = []
    for ar in (arset or range(1, R)):
        for br in range(ar+1, R):
            g = gadget(m, t, ar, br)
            if g is None: continue
            H = set(g)
            for n in range(1, t+1):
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
                    for c0 in range(m, m+t-n+1):
                        A = lo-2-c0-n
                        dlo, dhi = A+n+1-hh, A+n+1+hh
                        comb = [A+n+2-s+2*j for j in range(s)]
                        core = set(range(dlo, dhi+1)) - set(comb)
                        if not core <= Dzs: continue
                        G = [c for c in comb if c in Dzs]
                        if len(G) != w: continue
                        Dw = [r for r in Dz if r not in core and r not in G]
                        WX = [x for x in X if not (c0 < x <= c0+n)]
                        sol = match(G+[mu(x) for x in G], WX, Dw)
                        if sol is not None:
                            out.append(dict(ar=ar, br=br, gad=g, n=n, w=w, s=s, h=hh, c0=c0, G=G, wing=sol, lo=lo))
                            if verbose: print('   ', m, t, (ar, br), 'n', n, 'w', w, 's', s, 'h', hh, 'c0', c0, 'G', G, flush=True)
                            if len(out) >= want: return out
    return out

if __name__ == '__main__':
    m0, m1 = int(sys.argv[1]), int(sys.argv[2])
    ks = sys.argv[3]  # 'top' -> 6m-1, 6m+1
    for m in range(m0, m1+1):
        for k in ((6*m-1, 6*m+1) if ks == 'top' else range(4*m+3, 6*m+2, 2)):
            t = (k-3)//2
            r = search(m, t, want=3)
            print(m, k, 't', t, [(c['ar'], c['br'], c['n'], c['w'], c['s'], c['h'], c['c0'], c['G']) for c in r], flush=True)
