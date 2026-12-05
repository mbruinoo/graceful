import sys
from hsat import solve
for J in map(int, sys.argv[2:]):
    k = J//2; H = set(range(k+1, 3*k+1)) - {2*k-1} | {k-1}
    res = solve(J, float(sys.argv[1]), fixH=H)
    if not res: print(J, "none", flush=True); continue
    H, P, Q, obj, opt = res
    print(f"J={J} reg={obj} opt={opt}")
    print("  leaves:", " ".join(f"{h}-{c}({abs(h-c)})" for h, c in P))
    print("  slots: ", " ".join(f"{h}>{t}({t-h})" for h, t in Q), flush=True)
