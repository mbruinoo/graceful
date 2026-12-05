# High part in (a,b) coordinates: a in [1,2r], b in [1,2r] u {2r+2} minus {r+2};
# u = b-a must be {2,4,..,2r} u {-1,-3,..,-(2r-1)} once each.  Min starts over strides.
import sys
from head import run
secs = float(sys.argv[1]); strides = [int(p) for p in sys.argv[2].split(",")]
for r in map(int, sys.argv[3:]):
    I = list(range(1, 2*r+1)); B = [b for b in list(range(1, 2*r+1)) + [2*r+2] if b != r+2]
    # head.run uses sums i+j; transform b -> -b so that sum a + (-b) = -u ... use offset: j = 3r - b
    off = 3*r
    Jset = [off - b for b in B]
    S = [off - u for u in list(range(2, 2*r+1, 2)) + list(range(-1, -2*r, -2))]
    out = run(r, strides, secs, I=I, Jset=Jset, S=S)
    if out is None: print(r, "none"); continue
    ob, opt, P = out
    print(f"r={r} starts={ob} opt={opt}:", " ".join(f"{a}:{off-j}" for a, j in P), flush=True)
