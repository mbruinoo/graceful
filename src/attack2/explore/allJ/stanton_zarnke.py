# The classical labelling of symmetrical trees (Stanton-Zarnke Delta+1 construction, as given in Robeva's
# survey, arXiv:1403.1564, Thm 2.19/2.22), applied to S(J,2,M) and complemented so that the centre is 0.
# Question: is it a growth placement (lengths decreasing outward)? (It is graceful by construction.)
import sys
from checkall import check
def sz(J, M):
    nT = M + 2; m = J*nT; st = []
    for i in range(J):
        mid = i*nT; leaves = [i*nT + c for c in range(1, M+1)]; hub = (J-i-1)*nT + M + 1
        st.append((m - mid, m - hub, [m - x for x in leaves]))
    return st
for J in range(2, 9):
    print(J, [check(J, M, sz(J, M)) for M in range(1, 6)])
