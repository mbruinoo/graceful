# two spine nodes, arms (1) and (1,1,1): any gap labelling, for K1 = 0..2 and K2 = 0..9; and single node with 3+ arms, K up to 12
from ex import run
for A,B in (((1,),(1,1,1)),((1,),(2,2)),((1,),(1,1,2))):
    for k in range(3):print(A,B,'K1 =',k,'K2 = 0..12',run([('F',[(k,A),(x,B)]) for x in range(13)],20000000,2),flush=True)
for a in ((1,1,1),(1,1,2),(2,2,2),(1,2,3),(3,3,3),(1,1,1,1),(2,2,2,2),(1,1,1,1,1)):print('one node',a,'K = 0..14',set(run([('F',[(x,a)]) for x in range(15)],20000000,2)),flush=True)
