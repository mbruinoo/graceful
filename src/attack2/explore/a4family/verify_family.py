# verify_family.py -- check family_q2 against (1) the hypotheses of Lemma 22.1 (check.hyp),
# (2) the older stems3/verify_core.py checker, (3) the tree definition directly for M = 2..Mmax.
#   python3 -B verify_family.py Jhyp Jtree Mmax
import sys
sys.path.insert(0, '../stems3')
from verify_core import verify
from check import hyp, tree
from family_q2 import core
Jh, Jt, Mm = map(int, sys.argv[1:4])
bad = 0
for J in range(5, Jh + 1, 2):
    c = core(J)
    r1 = hyp(J, c); r2 = verify(dict(J=J, A=4, q=2, tau=2, beta=4, core=c))
    if r1 != 'ok' or r2 != 'ok': print('HYP FAIL', J, r1, r2); bad += 1
    if J <= Jt:
        for M in range(2, Mm + 1):
            r = tree(J, c, M)
            if r != 'ok': print('TREE FAIL', J, M, r); bad += 1
print('odd J 5..%d hypotheses (two checkers), trees for J <= %d and M = 2..%d: %d failures' % (Jh, Jt, Mm, bad))
