import sys, time
from cpref import *
H = int(sys.argv[1]) if len(sys.argv) > 1 else 500
fails = []; unc = []; cnt = {'I':0,'R':0,'S':0}; tot=0
rr = {}
t0=time.time()
for h in range(1, H+1):
    for s in range(0, h+2):
        rule, sg = select_and_solve(h, s)
        tot += 1
        if sg is None:
            unc.append((h, s, rule)); continue
        cnt[rule] += 1
        if not is_cp(sg, h, s):
            fails.append((h, s, rule))
        # R7 range equivalence with n-conditions
        n, q, Q, e = params(h, s)
        if q >= 2:
            lhs = (e == 0 and 3*s <= h+1) or (e == 1 and 3*s <= h+4)
            rhs = (n <= 5*Q-1+4*e)
            if lhs != rhs: fails.append(('rangeeq', h, s))
print('H<=', H, 'instances', tot, 'rule counts', cnt, 'failures', len(fails), fails[:10], 'uncovered', len(unc), unc[:10], 'time', round(time.time()-t0))
