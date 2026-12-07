"""BB with P = two odd intervals P1, P2 and interval-to-interval centred pairings.
f: X split into two intervals mapped (as sums) onto P1, P2; g: P1, P2 mapped (as diffs)
onto a second split of X.  Each pairing of odd-length intervals gives an interval of
the same length centred at the sum / difference of centres.  Search positions."""
import sys

def tiles(m, t):
    N = m + 4*t; out = []
    for L1 in range(1, t, 2):
        L2 = t - L1
        if L2 % 2 == 0: continue
        for fo in (0, 1):          # f: low part of X goes to P1 (fo=0) or P2
            for go in (0, 1):
                # X splits; centres (times 2 to stay integral)
                def split(first):
                    a = L1 if first == 0 else L2
                    lowc2 = 2*m + a + 1; highc2 = 2*m + 2*a + (t-a) + 1
                    return (lowc2, highc2) if first == 0 else (highc2, lowc2)
                fx1, fx2 = split(fo)   # doubled centres of X-parts paired with P1, P2 under f
                gx1, gx2 = split(go)
                for y1 in range(m+t, N-L1+1):
                    c1 = 2*y1 + L1 + 1
                    for y2 in range(y1+L1, N-L2+1):
                        c2 = 2*y2 + L2 + 1
                        ivs = [(m+1, m+t)]
                        ivs.append((y1+1, y1+L1)); ivs.append((y2+1, y2+L2))
                        for c, L in ((c1+fx1, L1), (c2+fx2, L2), (c1-gx1, L1), (c2-gx2, L2)):
                            if c % 2: break
                            ivs.append((c//2 - L//2 - 1 + 1 - 0, c//2 + L//2) if False else (c//2 - (L-1)//2, c//2 + (L-1)//2))
                        else:
                            ivs.sort()
                            if ivs[0][0] == m+1 and ivs[-1][1] == N and all(ivs[i][1]+1 == ivs[i+1][0] for i in range(len(ivs)-1)):
                                out.append((L1, fo, go, y1, y2, ivs))
    return out

if __name__ == '__main__':
    for m in range(1, int(sys.argv[1])+1):
        got = []
        for t in range(2*m+1, 3*m+3):
            r = tiles(m, t)
            got.append('#' if r else '.')
        print(m, ''.join(got))
