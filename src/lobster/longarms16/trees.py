# LONG_ARMS_16.md section 6: rough labellings for real trees (../longarms6/realize.cpp), and one spoilt copy.
import sys
from chain import *
E = Leaf
two = J(E(24), J(E(220), J(E(1800), E(1300), 64), 8), 1)                     # two S above (X, Y)
ups = J(E(80), J(J(E(840), E(600), 64), J(E(760), E(560), 64), 8), 1)    # one S above ((X,Y),(X,Y))
for name, N, row in (('two', two, 'inside'), ('upside', ups, 'upside down')):
    for k in ((67,) if name == 'two' else range(1, 200)):
        z = N.size*k/200; used = []; Z = first(N, z, used)
        if Z and used[-1] == row and (name == 'two' or z < N.size*Q(2, 5)): break
    with open('certs/%s.txt' % name, 'w') as f:
        print('# %s: root at %s, row %s' % (name, z, row), file=f); ride.write_cert(Z, f)
    print(name, row, 'root at', float(z), 'of', float(N.size), '-', len(Z['order']), 'blocks')
L = open('certs/upside.txt').read().split('\n'); Ei = [i for i, l in enumerate(L) if l.startswith('E ')]
a, b = L[Ei[0]].split(), L[Ei[-1]].split(); a[-1], b[-1] = b[-1], a[-1]
L[Ei[0]], L[Ei[-1]] = ' '.join(a), ' '.join(b)
open('certs/control.txt', 'w').write('\n'.join(L))
