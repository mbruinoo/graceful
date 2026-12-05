# Even J, H = [k-1,3k] \ {x, 3k+1-x}, high part fixed: 2k+1->4k+1, [2k+3,3k]->[4k-1..3k+2], k+3->3k+1.
# Leaf min-block search for the rest, scanning x.
import sys
from subleafH import run
secs = float(sys.argv[1]); J = int(sys.argv[2]); k = J//2
xs = [int(a) for a in sys.argv[3:]] if len(sys.argv) > 3 else range(k+1, (3*k+1)//2 + 1)
for x in xs:
    y = 3*k+1-x
    if k+3 in (x, y): continue
    H = [c for c in range(k-1, 3*k+1) if c not in (x, y)]
    fixed = [(2*k+1, 4*k+1), (k+3, 3*k+1)] + [(2*k+2+j, 4*k-j) for j in range(1, k-2)]
    print(f"J={J} x=k{x-k:+d} y=2k{y-2*k:+d}", run(J, H, fixed, secs), flush=True)
