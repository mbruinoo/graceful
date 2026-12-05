# Even J: hub sets H = [k-1, 3k] minus {x, 3k+1-x}; leaf min-block search for each x.
import sys
from slotmin import leaves
from leafmin import fmtl
secs = float(sys.argv[1]); J = int(sys.argv[2]); k = J//2
for x in range(k, (3*k+1)//2 + 1):
    y = 3*k+1-x
    H = [c for c in range(k-1, 3*k+1) if c not in (x, y)]
    r = leaves(J, H, secs)
    print(f"J={J} x={x}(k{x-k:+d}) y={y}(2k{y-2*k:+d})", r if isinstance(r, str) else f"blocks={r[1]} opt={r[2]}: {fmtl(r[0])}", flush=True)
