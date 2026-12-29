# LONG_ARMS_14.md section 5: one whole tree.  P = junction over N = (S, B) and M = (X2, Y2); the lopsided junction N
# sits below P, and no stretch at P outweighs a branch.  Writes a rough labelling for ../longarms6/realize.cpp.
from fractions import Fraction as Q
from rows import *
X, Y, S, X2, Y2 = Q(420), Q(300), Q(40), Q(450), Q(350)
name, Z = N(X, Y, S, Q(240))                       # N, root on top at 240 (only the new order reaches it)
assert name == 'R10'
size = X + Y + WB + S + W; wP = 4*W; q = size + wP - 240
found = None
for off in (WB/2, WB/4, 3*WB/4):
    for M in Bs(X2, Y2, q + off):
        J = done(ride.join(ride.copy(Z), ride.copy(M), wP, True), W/25)
        if J: found = J; break
    if found: break
assert found
with open('certs/whole.txt', 'w') as f:
    print('# (S,B) beside (X2,Y2): X=420 Y=300 S=40 X2=450 Y2=350, parents 1, 4, 4, 4', file=f)
    ride.write_cert(found, f)
total = ride.check(found)[0]
print('%d blocks, total %s units, root at %s' % (len(found['order']), total, ride.rootpos(found)))
