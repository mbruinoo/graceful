import sys; from usubk import *
# k = 1 mod 4, m=(k-1)/2, jp=(k-5)/2. fix bottom: d=1 [1,m-5], d=3 [m-4,m+1], d=4 [m+2,m+8], (m+9) d=-12
for k in map(int, sys.argv[1:]):
    m = (k-1)//2; jp = (k-5)//2
    fix = [(i, i+1) for i in range(1, m-4)] + [(i, i+3) for i in range(m-4, m+2)] + [(i, i+4) for i in range(m+2, m+9)] + [(m+9, m-3)]
    r = solve(k, jp, secs=40, fix=fix, workers=4)
    if r is None: print('k=%d none' % k, flush=True); continue
    print('k=%d k%%16=%d %s blocks=%d' % (k, k % 16, r[0], len(diag(r[1], 0))))
    for a, b, st, d in diag(r[1], 0):
        if a >= m+9: print('   i [m%+d..k%+d]/%d d=%d  j k%+d..k%+d sums %d..%d' % (a-m, b-k, st, d, a+d-k, b+d-k, 2*a+d, 2*b+d), flush=True)
