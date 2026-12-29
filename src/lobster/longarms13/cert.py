# writes one solution of the new order (a place only it reaches) for ../longarms6/realize.cpp
from fractions import Fraction as Q
from rows import *
X, Y, S = Q(1066), Q(800), Q(100)
z = Q(600)
name, Z = N(X, Y, S, z)
assert name == 'R10' and ride.rootpos(Z) == z
with open('certs/r10.txt', 'w') as f:
    print('# junction beside junction: X=1066 Y=800 S=100 (parent stretches 1 and 4), root at 600, order %s' % name, file=f)
    ride.write_cert(Z, f)
print(name, len(Z['order']), 'blocks, total', ride.check(Z)[0])
