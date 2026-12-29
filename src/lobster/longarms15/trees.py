# LONG_ARMS_15.md section 5: three small N with the theorem's parent ratio v = 8 w (end stretches far below its sizes),
# one root place per row; rough labellings for ../longarms6/realize.cpp, and one spoilt copy as a control.
from rows15 import *
n = N(Q(620), Q(420), Q(64), Q(8), Q(1))
for row, z in (('inside', Q(300)), ('R3', n.B - 30), ('R4', n.B + 50)):
    got = n.build(z); assert got == row, (row, got)
    if row == 'inside': Z = n.inside(n.bee(z - n.v/2 - n.w, n.S + n.w), ride.stretch(n.S, n.v/2))
    elif row == 'R3': Z = done(ride.join(n.bee(z - n.w, 0), ride.whole(n.S), n.w, True), n.m, None)
    else:
        t = z - n.w - n.B
        Z = done(ride.join(ride.stretch(n.S, t), n.bee(n.B - t + n.v/2, 0), n.w, False), n.m, None)
    assert ride.rootpos(Z) == z
    with open('certs/%s.txt' % row, 'w') as f:
        print('# X=620 Y=420 S=64 v=8 w=1, root at %s, row %s' % (z, row), file=f); ride.write_cert(Z, f)
    print(row, len(Z['order']), 'blocks')
# control: the inside-row file with the boundaries of its first and last cut edges exchanged
L = open('certs/inside.txt').read().split('\n'); E = [i for i, l in enumerate(L) if l.startswith('E ')]
a, b = L[E[0]].split(), L[E[-1]].split(); a[-1], b[-1] = b[-1], a[-1]
L[E[0]], L[E[-1]] = ' '.join(a), ' '.join(b)
open('certs/control.txt', 'w').write('\n'.join(L))
