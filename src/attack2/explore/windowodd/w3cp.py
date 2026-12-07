"""Frame W3 (k = 2t+3): X = [m+1, m+t], region r in [1, 3t+6] (label m+t+r), mirror mu(r) = 3t+7-r,
3-cycle gadget a -> b -> c -> a (sum legs) with a+b+c = C (labels mu-symmetric).
Search: P_mid = centred interval of n = t - 2w avoiding the gadget, core = CP(h, s) onto
X_mid = [c0+1, c0+n], teeth + wing diffs fill the rest of the D-zone; wings by DFS."""
import sys
from itertools import combinations
from wings import match

def gadget(m, t, ar, br):
    base = m+t; R = 3*t+6
    cr = 2*t+7-m-ar-br
    labs = [ar, br, cr, ar+br+base, ar+cr+base, br+cr+base]
    if len(set(labs)) != 6 or min(labs) < 1 or max(labs) > R: return None
    return labs

def search(m, t, wmax=4, want=1, verbose=False):
    R = 3*t+6; mu = lambda r: R+1-r; base = m+t
    X = list(range(m+1, m+t+1)); out = []
    for ar in range(1, R):
        for br in range(ar+1, R):
            g = gadget(m, t, ar, br)
            if g is None: continue
            H = set(g)
            for w in range(0, wmax+1):
                n = t - 2*w
                if n < 1 or (R - n) % 2: continue
                lo = (R-n)//2 + 1; hi = lo + n - 1
                if any(lo <= h <= hi for h in H): continue
                Dz = [r for r in range(1, lo) if r not in H]
                if len(Dz) != t + w: continue
                for s in range(0, n+2):
                    if (n+s) % 2 == 0: continue
                    hh = (n+s-1)//2
                    if s > hh+1: continue
                    for c0 in range(m, m+t-n+1):
                        A = lo - 1 - c0 - n - 1
                        dlo, dhi = A + n+1-hh, A + n+1+hh
                        comb = {A + n + 2 - s + 2*j for j in range(s)}
                        core = set(range(dlo, dhi+1)) - comb
                        if not core <= set(Dz): continue
                        rest = [r for r in Dz if r not in core]
                        if len(rest) != 3*w: continue
                        WX = [x for x in X if not (c0 < x <= c0+n)]
                        for G in combinations(rest, w):
                            Dw = [r for r in rest if r not in G]
                            sol = match(list(G)+[mu(x) for x in G], WX, Dw)
                            if sol is not None:
                                out.append(dict(ar=ar, br=br, gad=g, w=w, s=s, h=hh, c0=c0, G=G, wing=sol, lo=lo))
                                if verbose: print('   ', m, t, 'ar,br', ar, br, 'gad', g, 'w', w, 's', s, 'c0', c0, 'G', G, flush=True)
                                if len(out) >= want: return out
                                break
    return out

if __name__ == '__main__':
    m0, m1 = int(sys.argv[1]), int(sys.argv[2]); wmax = int(sys.argv[3])
    for m in range(m0, m1+1):
        for k in range(4*m+3, 6*m+2, 2):
            t = (k-3)//2
            r = search(m, t, wmax)
            print(m, k, 't', t, [(c['ar'], c['br'], c['w'], c['s'], c['c0'], c['G']) for c in r], flush=True)
