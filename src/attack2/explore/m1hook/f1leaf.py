import sys
from slotmin import leaves
from leafmin import fmtl
secs = float(sys.argv[1])
for J in map(int, sys.argv[2:]):
    k = J//2; H = [1, k] + list(range(k+3, 3*k+1))
    r = leaves(J, H, secs)
    print(f"J={J} k={k} r={(k-1)//2}", r if isinstance(r, str) else f"blocks={r[1]} opt={r[2]}: {fmtl(r[0])}", flush=True)
