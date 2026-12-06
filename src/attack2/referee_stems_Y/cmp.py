import sys, random
sys.path.insert(0, '/home/user/graceful/src/attack2/explore/pk4'); sys.path.insert(0, '/home/user/graceful/src/attack2/explore/a4even')
import os; os.chdir('/home/user/graceful/src/attack2/explore/pk4')
import pk4, ref_y
from collections import Counter
diff = [k for k in range(38, 6001) if ref_y.inclass(k) and sorted(pk4.pairs(k)) != sorted(ref_y.pairs(k))]
print('pk4.py vs referee pairs, differing k:', diff[:10], 'classes agree:', all(pk4.classes(k) == ref_y.inclass(k) for k in range(1, 6001)))
# resP vs my P(k) definition
import resP
bad = []
for k in range(10, 400, 2):
    hubs, need, leaves, Ls = resP.data(k)
    H, L, Ln = ref_y.P_def(k)
    if Counter(need) != H or sorted(leaves) != L or sorted(Ls) != Ln: bad.append(k)
print('resP.data vs README P(k) (k even 10..398) mismatches:', bad[:10])
# negative control on tree checker
random.seed(1); rej = 0; N = 0
for k in (38, 58, 70):
    P = ref_y.pairs(k)
    for _ in range(30):
        Q = list(P); a, b = random.sample(range(len(Q)), 2)
        if Q[a][1] == Q[b][1]: continue
        Q[a], Q[b] = (Q[a][0], Q[b][1]), (Q[b][0], Q[a][1]); N += 1
        try:
            m, E, S = ref_y.tree(k, 3, Q); r = ref_y.check_tree(k, 3, m, E, S)
        except AssertionError: r = 'assert'
        rej += r != 'ok'
print('negative control: rejected', rej, 'of', N)
