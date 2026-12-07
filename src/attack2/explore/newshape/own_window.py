"""Own check, independent checker: families E (even k) and R3 (k=6m+3) from window/, from the definition."""
import sys
sys.path.insert(0, "../window"); sys.path.insert(0, "../cpsum"); sys.path.insert(0, "../topblock3")
import even, r3
def ok(m, k, legs):
    if len(legs) != k: return False
    lab = sorted(x for l in legs for x in l[:2])
    num = sorted([l[0] for l in legs] + [abs(l[0]-l[1]) for l in legs])
    R = list(range(m+1, m+2*k+1))
    return lab == R and num == R and all(abs(a-b) < a for a, b in legs)
M = int(sys.argv[1]); bad = []; c = 0
for m in range(1, M+1):
    for u in range(0, m+2):
        c += 1
        if not ok(m, 4*m+2+2*u, even.E_legs(m, u)): bad.append(("E", m, u))
    c += 1
    if not ok(m, 6*m+3, r3.R3_legs(m)): bad.append(("R3", m))
print(f"own checker: E(m,u) and R3(m), m <= {M}: {c} blocks, failures {bad}")
