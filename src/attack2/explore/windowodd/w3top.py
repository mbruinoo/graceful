"""Frame W3 near the top of the window: like w3cp2 but the teeth may differ from the CP comb
holes by up to `slack` swaps (comb holes used as wing diffs / non-comb positions used as teeth)."""
import sys
from itertools import combinations
from wings import match
from w3cp import gadget

def search(m, t, want=1, slack=2, ars=None, verbose=False, nset=None):
    R = 3*t+6; mu = lambda r: R+1-r
    X = list(range(m+1, m+t+1)); out = []
    for ar in (ars or range(1, R)):
        for br in range(ar+1, R):
            g = gadget(m, t, ar, br)
            if g is None: continue
            H = set(g)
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
                    for c0 in range(m, m+t-n+1):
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
                                    G = base + list(Ad)
                                    Gs = set(G)
                                    Dw = [r for r in rest if r not in Gs]
                                    sol = match(G+[mu(x) for x in G], WX, Dw)
                                    if sol is not None:
                                        out.append(dict(ar=ar, br=br, gad=g, n=n, w=w, s=s, h=hh, c0=c0, G=sorted(G), wing=sol, lo=lo))
                                        if verbose: print('   ', m, t, (ar, br), 'n', n, 'w', w, 's', s, 'h', hh, 'c0', c0, 'G', sorted(G), flush=True)
                                        found = True; break
                                if found: break
                            if found: break
                        if found and len(out) >= want: return out
    return out

if __name__ == '__main__':
    m0, m1, slack = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    for m in range(m0, m1+1):
        for k in (6*m-1, 6*m+1):
            t = (k-3)//2
            r = search(m, t, want=2, slack=slack)
            print(m, k, 't', t, [(c['ar'], c['br'], c['n'], c['w'], c['s'], c['h'], c['c0'], c['G']) for c in r], flush=True)
