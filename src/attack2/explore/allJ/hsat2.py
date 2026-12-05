# J = 2 mod 4: try near-interval hub sets H (one cell moved by k) for the hooked condition
import sys
from hsat import solve
J = int(sys.argv[1]); k = J//2; secs = float(sys.argv[2])
cands = []
for x in range(k+1, 2*k): cands.append((f"[k+1,3k] x={x}->x-k (x-k={x-k})", set(range(k+1, 3*k+1)) - {x} | {x-k}))
for y in range(2*k+2, 3*k): cands.append((f"[k,3k-1] y={y}->y+k (y-k={y-k})", set(range(k, 3*k)) - {y} | {y+k}))
for name, H in cands:
    res = solve(J, secs, fixH=H)
    print(J, name, "found" if res else "none", flush=True)
