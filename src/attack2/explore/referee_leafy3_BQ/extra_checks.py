"""BQ: sanity/sharpness checks for the rules (are the stated side conditions needed? is min() in T3 redundant?)"""
import itertools
from threearm_test import *
# 1. S2R' with odd s1 must fail somewhere (parity is genuinely needed); S2R with even s2 likewise
bad = {"S2Rp_odd": 0, "S2R_even": 0, "tot": 0}
for beta in range(1, 4):
    for s in itertools.product(range(1, 7), repeat=3):
        s1, s2, s3 = s
        if s1 % 2 == 1:
            try: S2Rp.__wrapped__
            except AttributeError: pass
            try:
                # run without the assert
                order, edges = row_seed(beta, s3); st = St(order, edges); c = st.lab("c")
                run(st, c + 2, 2, "b" + "a" * s1)
                g2, r2 = c + 3 + s1 // 2, 2 + s1 // 2   # integer division
                if st.order[g2 + r2 - 1] != "u2": raise Fail("")
                run(st, g2, r2, "b" * (s2 - 1)); 
                if not same_tree(st, beta, s): raise Fail("")
            except Fail: bad["S2Rp_odd"] += 1
            bad["tot"] += 1
print("S2R' with odd s1: fails in", bad["S2Rp_odd"], "of", bad["tot"], "(parity needed)")
# 2. T3: is min(s3-t3, d+t3+1) always s3-t3 under the d-range condition?
diff = 0; cnt = 0
for beta in range(1, 30):
    for d in range(0, beta // 2 + 1):
        t3 = beta - 2 * d
        for s3 in range(t3 + 1, d + 2 * t3 + 2):
            cnt += 1
            if min(s3 - t3, d + t3 + 1) != s3 - t3: diff += 1
print("T3 min() differs from s3-t3 in", diff, "of", cnt, "admissible (beta,d,s3)")
# 3. d-interval union covers [2,2beta+1] (and 1 iff beta even)
for beta in range(1, 60):
    cov = set()
    for d in range(0, beta // 2 + 1):
        t3 = beta - 2 * d
        cov |= set(range(t3 + 1, d + 2 * t3 + 2))
    want = set(range(2 if beta % 2 else 1, 2 * beta + 2))
    assert cov == want, (beta, sorted(cov))
    # do the d-intervals strictly overlap (share an element) for consecutive d?
    ov = all(set(range(beta-2*d+1, 2*beta-3*d+2)) & set(range(beta-2*(d+1)+1, 2*beta-3*(d+1)+2)) for d in range(0, beta//2))
    if not ov: print("  beta=%d: consecutive d-intervals abut but do not overlap" % beta)
print("d-intervals cover [2,2beta+1] (and 1 for even beta), beta<=59")
