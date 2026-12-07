"""Frame search: 3-cycle core of width n = 2m+1-t (rotation pairings) on outer intervals
Y, B, C, plus a 2-cycle X <-> P where P = the t teeth of a centred comb removed from the
inner interval of one cycle class (that class uses CP(m, t), inner width 2m+1).
D = P - X (teeth up, X up: an interval), S = P + X (teeth up, X down: an interval).
Labels must tile [m+1, m+2k], k = 2t + 3n = 6m+3-t.  X u Y = [m+1, 3m+1]."""
import sys
from itertools import product

def iv(c, w):          # interval of width w centred at c (w odd) -> (lo, hi)
    h = (w-1)//2; return (c-h, c+h)

def search(m, t, verbose=False):
    K = 2*m+1; n = K - t; k = 2*t + 3*n; top = m + 2*k
    sols = []
    for xy in (0, 1):
        if xy == 0: X = (m+1, m+t); Y = (m+t+1, 3*m+1)
        else: Y = (m+1, m+n); X = (m+n+1, 3*m+1)
        a = (Y[0]+Y[1])//2
        for b in range(3*m+2, top):
            for c in range(3*m+2, top):
                if c == b: continue
                for signs in product((1, -1), repeat=3):
                    # classes: Y->B, B->C, C->Y  (outer, d)
                    cls = [(a, b), (b, c), (c, a)]
                    inn = [o + s*d for (o, d), s in zip(cls, signs)]
                    if any(s == -1 and o - d <= d for (o, d), s in zip(cls, signs)): continue
                    for host in range(3):
                        segs = [X, Y, iv(b, n), iv(c, n)]
                        ok = True
                        for j in range(3):
                            w = K if j == host else n
                            segs.append(iv(inn[j], w))
                        ch = inn[host]
                        P0 = ch - t + 1                       # teeth P0, P0+2, ..., P0+2t-2
                        segs.append((P0 - X[0] - 0, P0 - X[0] + t - 1))   # D: p_l - (X0+l) = P0 - X0 + l
                        segs.append((P0 + X[1], P0 + X[1] + t - 1))       # S: p_l + (X1 - l) = P0 + X1 + l
                        segs.sort()
                        if segs[0][0] != m+1 or segs[-1][1] != top: continue
                        good = all(segs[i][1] + 1 == segs[i+1][0] for i in range(len(segs)-1)) and all(s[0] <= s[1] for s in segs)
                        if good:
                            sols.append((xy, b, c, signs, host))
                            if verbose: print('  sol', m, t, xy, b, c, signs, host, segs)
    return sols

if __name__ == '__main__':
    m = int(sys.argv[1])
    for t in range(2, m+2, 2):
        print(m, t, 'k', 6*m+3-t, search(m, t, verbose=True)[:4], flush=True)
