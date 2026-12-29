# relax.py: LONG_ARMS_9.md. The rule of LONG_ARMS_8.md section 2 with LONG parent stretches: every parent stretch is r
# times the end stretches.  For each height, the share of asked root positions that still build (each checked exactly),
# and the share of skeletons with at least one.  usage: python3 relax.py spread trees seconds
import sys, random, time, signal
from fractions import Fraction as Q
sys.path.insert(0, '../longarms6')
import ride
OFF = [Q(k, 10) for k in (5, 1, 9, 3, 7)]
def buildfree(N, q, memo):                      # as ride.buildfree, with more starting points: the root block is wide
    if N.kids is None: return ride.whole(N.size) if 0 < q < N.size else None
    key = ('free', id(N), q)
    if key in memo: return memo[key]
    memo[key] = None
    for off in OFF:
        z = q + off*N.w
        if not 0 <= z <= N.size: continue
        for S in ride.build(N, z, memo):
            top = ride.rootpos(S)
            if top - N.w < q < top: memo[key] = S; return S
    return None
ride.buildfree = buildfree
def skeleton(h, rng, w, spread, full, step=1):
    if h == 0: return ride.Node(size=Q(rng.randrange(1000, int(1000*spread)+1), 1000))
    X = skeleton(h-1, rng, w*step, spread, full, step); Y = skeleton(h-1 if full else rng.randrange(max(0, h-2), h), rng, w*step, spread, full, step)
    return ride.Node(kids=(X, Y), w=w)
if __name__ == '__main__':
    spread, trees, limit = float(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    print('end stretches 1 to %g, complete binary skeletons; entry = share of 20 root positions built / skeletons with one' % spread)
    print('parent w:' + ''.join('%12g' % r for r in (0.001, 0.03, 0.1, 0.3, 1, 3)))
    step = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    print('a junction stretch is %d x the one above it; the column is the LOWEST junctions\' stretch' % step)
    start = time.time()
    for h in (1, 2, 3, 4):
        row = 'height %d ' % h
        for r in (0.001, 0.03, 0.1, 0.3, 1, 3):
            rng = random.Random(7); ok = asked = some = done = 0; t0 = time.time()
            for _ in range(trees):
                T = skeleton(h, rng, Q(int(r*1000), 1000)/step**(h-1), spread, True, step); memo = {}; got = 0
                for k in range(20):
                    z = T.size*Q(rng.randrange(1, 10000), 10000); got += bool(ride.build(T, z, memo)); asked += 1
                ok += got; some += got > 0; done += 1
                if time.time()-t0 > limit: break
            row += '  %4.2f/%-5s' % (ok/asked, '%d/%d' % (some, done))
            
        print(row, flush=True)
