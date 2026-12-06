import sys; from usub import *
# jp = 2t-1, fix bottom: d=1 on [1,2t-4], d=3 on [2t-3,2t+1], d=4 on [2t+2,2t+8], (2t+9, 2t-2)
for t in map(int, sys.argv[1:]):
    jp = 2*t-1
    fix = [(i, i+1) for i in range(1, 2*t-3)] + [(i, i+3) for i in range(2*t-3, 2*t+2)] + [(i, i+4) for i in range(2*t+2, 2*t+9)] + [(2*t+9, 2*t-2)]
    r = solve(t, jp, secs=30, fix=fix)
    if r is None: print('t=%d none' % t); continue
    print('t=%d %s blocks=%d' % (t, r[0], len(diag(r[1], t))))
    for a, b, st, d in diag(r[1], t):
        if a >= 2*t+9: print('   i [%s..%s]/%d d=%d  j %s..%s sums %d..%d' % (r4(a, t), r4(b, t), st, d, r4(a+d,t), r4(b+d,t), 2*a+d, 2*b+d), flush=True)
