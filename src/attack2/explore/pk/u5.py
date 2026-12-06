# U'(k) for k = 10 mod 12 with A4 (i even in [m+3,2m], j=i-2) and (1,0) fixed; step-2 objective.
import sys, usolve
for k in map(int, sys.argv[2:]):
    m = k//2
    fix = [(1, 0)] + [(i, i-2) for i in range(m+3, 2*m+1, 2)]
    r = usolve.solve(k, float(sys.argv[1]), True, fix)
    print('k=%d m=%d' % (k, m), r[0] if r else None)
    if not r: continue
    P = r[1]; used = set()
    for e in P:
        if e in used: continue
        run = [e]
        while (run[-1][0]+2, run[-1][1]+2) in P: run.append((run[-1][0]+2, run[-1][1]+2))
        used.update(run)
        print('   i %d..%d  j %d..%d (i-j=%d) sums %d..%d' % (run[0][0], run[-1][0], run[0][1], run[-1][1], e[0]-e[1], sum(run[0]), sum(run[-1])))
    sys.stdout.flush()
