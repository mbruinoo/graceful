# real.py: LONG_ARMS_10.md section 4.  Trees meeting the NEW conditions.  (a) page six's program (ride.py, exact
# fractions, every rough-labelling condition re-checked) must build the root at every asked position of [3W, |N| - 3W];
# (b) page eight's whole-number step (places.py) on the resulting block orders, at the node counts it needs.
import sys, random
from fractions import Fraction as Q
sys.path.insert(0, '../longarms6'); sys.path.insert(0, '../longarms8'); sys.path.insert(0, '../longarms9')
from relax import ride
from places import places
from check import make, W
from pos import J, Leaf
def conv(N, unit):                  # pos tree -> ride tree, lengths in nodes: W becomes `unit` nodes
    if N.h == 0: return ride.Node(size=Q(N.size*unit//W))
    return ride.Node(kids=(conv(N.kids[0], unit), conv(N.kids[1], unit)), w=Q(N.w*unit//W))
e = 5
if __name__ != "__main__": H_RANGE = ()
else: H_RANGE = (1, 2, 3, 4)
for H in H_RANGE:
    rng = random.Random(100+H); unit = 4**(H-1) * 2**H * (320*e + 1200)          # lowest parent stretch in nodes
    ok = n = edges = badp = 0
    for t in range(10):
        N = None
        while N is None: N = make(H, int(rng.uniform(150, 400)*W*2.3**H), rng, H, 'ok')
        T = conv(N, unit); memo = {}
        lo = 3*unit; hi = T.size - 3*unit
        zs = [lo, hi] + [Q(rng.randrange(int(lo)+1, int(hi))) for _ in range(20)]
        for i, z in enumerate(zs):
            Ss = ride.build(T, z, memo); n += 1
            if not Ss: continue
            m = ride.check(Ss[0])[1]; ok += 1
            if i < 5 and m >= unit // 4**(H-1) // 20:
                a, b = places(Ss[0], rng, e, 1); edges += a; badp += b
    print('height %d: built %d of %d asked positions in [3W, size - 3W]; end places: %d cut edges solved, %d out of range' % (H, ok, n, edges, badp), flush=True)
