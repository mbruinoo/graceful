# option Y with the explicit lower part fixed; solve the upper part with the block objective.
import sys, cpfix, typefit
def lower(k):
    P = [(h, 2*k-h) for h in range(k+1, 3*k//2+1)] + [(h, 2*k-1-h) for h in range(3*k//2+1, 2*k-1)]
    P.append((5*k//2-1, k//2-1)); return P
if __name__ == "__main__":
    for k in map(int, sys.argv[2:]):
        up = {h: 1 for h in range(2*k+3, 3*k+1)}; up[5*k//2-1] = 0; up[2*k+1] = 2
        r = cpfix.run(k, float(sys.argv[1]), up=up, fix=lower(k))
        cpfix.show(k, r)
        if r: print('   fit:', typefit.fit(k, r[1])[0])
