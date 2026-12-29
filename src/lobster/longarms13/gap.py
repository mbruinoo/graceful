# Second part, step 1: the gap at |B| - |S|, with one more cut.  The parent stretch of the new junction (cut.py's orders)
# or of B is cut in two; B or S may be first.  usage: python3 gap.py X Y S offset seconds
import sys, time, itertools
from fractions import Fraction as Q
from rows import *
sys.path.insert(0, '../longarms10')
import cut
from brute import flip
cut.SH = [Q(1, 8), Q(1, 2), Q(7, 8)]

def cutBs(X, Y, zb):
    """B with its OWN parent stretch cut in two, root on top at zb"""
    for P, F in ((Y, X), (X, Y)):
        for c in (0, F, WB, F + WB, -F, -WB/2, -WB/8, -7*WB/8, F + WB/2, F - WB/2):
            t = zb - c
            if not 0 < t <= P: continue
            for S in stretches(P, t):
                for name, Z in cut.cands(S, ride.whole(F), WB):
                    if ride.rootpos(Z) != zb or 'uncut' in name: continue
                    Z = done(Z)
                    if Z: yield Z

def search(X, Y, S, z, sec):
    size = X + Y + WB; t0 = time.time(); tried = 0
    offs = [a*S + Q(b, 4) for a in (0, -1, 1, -2) for b in (0, -4, -2, -8, -12, -16, -20, -28, 2, 4, 8, 12)]
    offs.sort(key=lambda c: abs(c - round(c/S)*S))
    # 1: N's parent stretch cut, B first
    for off in offs:
        if time.time() - t0 > sec/3: break
        zb = z + off
        if not 0 < zb <= size: continue
        for B in Bs(X, Y, zb):
            for name, Z in cut.cands(B, ride.whole(S), W):
                tried += 1
                if ride.rootpos(Z) == z and done(Z, MN): return 'B first, ' + name, tried
    # 2: N's parent stretch cut, S first, B free
    for off in offs:
        if time.time() - t0 > 2*sec/3: break
        t = z - off - size
        for tt in (t, z - off, -off):
            if not 0 < tt <= S: continue
            for T in stretches(S, tt):
                for xz in (size - tt, size - tt + W, tt + W, size + W - tt, X - tt, Y - tt, X + tt, size - S + tt):
                    for o in (WB/2, WB/8):
                        if not 0 < xz + o <= size: continue
                        for B in itertools.islice(Bs(X, Y, xz + o), 3):
                            for name, Z in cut.cands(T, B, W):
                                tried += 1
                                if ride.rootpos(Z) == z and done(Z, MN): return 'S first, ' + name, tried
                        if time.time() - t0 > 2*sec/3: break
    # 3: B's parent stretch cut, then the new order (S inside), and also B turned over
    for t1 in (7*W/2, 2*W, W/2, S - 2*W, S/2 + W):
        for d in (0, -1, 1, -2, 2, -4, 4, WB, -WB):
            zb = z - t1 - W + Q(d, 1)
            if not 0 < zb <= size or time.time() - t0 > sec: continue
            for B in cutBs(X, Y, zb):
                for BB in (B, flip(B)):
                    for Z in inside(BB, S, t1):
                        tried += 1
                        if ride.rootpos(Z) == z: return "B's parent stretch cut, S inside", tried
    return None, tried

if __name__ == '__main__':
    X, Y, S = map(int, sys.argv[1:4]); size = X + Y + WB
    for off in sys.argv[4:-1]:
        z = size - S + Q(off)
        print('X=%d Y=%d S=%d |B|/S=%.0f place |B|-S%+g w:' % (X, Y, S, size/S, float(Q(off))), search(Q(X), Q(Y), Q(S), z, float(sys.argv[-1])), flush=True)
