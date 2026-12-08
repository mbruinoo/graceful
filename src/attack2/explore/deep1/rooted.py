"""rooted.py: induction hypotheses tested on all rooted trees with m <= M edges.
 H_recv(T,v):  some L+D-buildable placement of T has v as an L-receiver (Lemma IC) at some usable gap.
 H_zero(T,v):  some L+D-buildable placement of T has v at label 0 (or m: complement).
 H_any0(T,v):  some graceful placement has v at label 0 (0-rotatability, no buildability asked).
 H_D(T,v):     some L+D-buildable placement of T admits a D move or L move whose new leaf hangs on v."""
import sys, pickle, collections, pl
from bld import adj

def canon(A, v, p=-1):
    return '(' + ''.join(sorted(canon(A, w, v) for w in A[v] if w != p)) + ')'

M = int(sys.argv[1])
allp, bL, bLD = pickle.load(open('bld%d.pkl' % M, 'rb'))
for m in range(2, M + 1):
    allR = set(); recv = set(); zero = set(); any0 = set(); recvL = set(); zeroL = set(); dfeed = set()
    for lo in allp[m]:
        A = adj(lo)
        cs = [canon(A, v) for v in range(m + 1)]
        allR.update(cs); any0.add(cs[0]); any0.add(cs[m])
        b = lo in bLD[m]; bl = lo in bL[m]
        if not b: continue
        zero.add(cs[0]); zero.add(cs[m])
        if bl: zeroL.add(cs[0]); zeroL.add(cs[m])
        for g, t, nlo in pl.L_moves(lo):
            recv.add(cs[t])
            if bl: recvL.add(cs[t])
        dfeed.update(cs[t] for _, _, tx, ty, _ in pl.D_moves(lo) for t in (tx, ty))
    dfeed |= recv
    print('m=%d rooted trees %d | v at 0, any placement: miss %d | v at 0, LD-buildable: miss %d | v L-receiver, LD-buildable: miss %d | v fed by L or D, LD-buildable: miss %d | L-only versions: zero miss %d, recv miss %d'
          % (m, len(allR), len(allR - any0), len(allR - zero), len(allR - recv), len(allR - dfeed), len(allR - zeroL), len(allR - recvL)))
    sys.stdout.flush()
    miss = sorted(allR - recv, key=len)[:5]
    if miss: print('   first misses (v L-receiver):', miss)
    miss = sorted(allR - any0, key=len)[:5]
    if miss: print('   first misses (v at 0 at all):', miss)
