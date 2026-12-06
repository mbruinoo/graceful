import sys; from uev import *
for k in map(int, sys.argv[1:]):
    h = k//2
    fix = [(1, 0), (3, 2)] + [(i, i-1) for i in range(4, h-4)] + [(i, i-4) for i in range(h+9, k-9) ]
    st, P = solve(k, secs=40, fix=fix)
    if P is None: print('k=%d %s' % (k, st), flush=True); continue
    print('k=%d k%%12=%d %s blocks=%d' % (k, k % 12, st, len(diag(P, 0))))
    for a, b, s, d in diag(P, 0):
        if not (d == -1 and b < h-5):
            print('   i [h%+d..k%+d]/%d d=%d  j h%+d..k%+d sums %d..%d' % (a-h, b-k, s, d, a+d-h, b+d-k, 2*a+d, 2*b+d), flush=True)
