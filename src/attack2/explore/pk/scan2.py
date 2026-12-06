# scan2.py -- R-like 4-block templates for P(k), k even; leftover solved by DFS.
import sys, hook
def run(k, W=14):
    res = []
    h2 = k//2
    for a in range(h2-W, h2+W):
        for e in range(h2-W, h2+W):
            for t1 in (0, 1, 2):
                for t2 in (0, 1):
                    for cC in range(2*k-1-t2, 2*k+2-t2):
                        for t3 in (0, 1):
                            for cE in range(6*k+1+t3, 6*k+4+t3):
                                for t4 in (0, 1, 2):
                                    bl = [(k+1, k+a, 2*k), (k+a+1+t1, 2*k-2-t2, cC), (2*k+3+t3, 2*k+2+e, cE), (2*k+3+e+t4, 3*k-1, 6*k+3), (3*k, 3*k, 6*k+1)]
                                    lo = hook.leftover(k, bl)
                                    if lo is None: continue
                                    if sum(lo[0].values()) > 7: continue
                                    s = hook.solve(*lo[:3], cap=5000)
                                    if s: res.append((a-h2, e-h2, t1, t2, cC-2*k, t3, cE-6*k, t4, tuple(sorted(s))))
    return res
if __name__ == "__main__":
    for k in map(int, sys.argv[1:]):
        r = run(k)
        print(k, len(r))
        for x in r: print('  ', x[:8], [(h-2*k if h > 1.5*k else h-k, f) for h, f in x[8]])
        sys.stdout.flush()
