"""Lift every stored frame-Phi block in mix23/framescan_opt.out (data only) three times; check each from the definition."""
import ast
src = open("check.py").read().replace("\nmain()\n", "\n"); ns = {}; exec(compile(src, "check.py", "exec"), ns)
n0 = n1 = atc = 0
for line in open("../mix23/framescan_opt.out"):
    s = line.strip()
    if not s.startswith("block"): continue
    a = s.split(None, 4); m = int(a[1]); legs = ast.literal_eval(a[4])
    E, O = ns['check_block'](m, legs); assert (E, O) == (int(a[2]), int(a[3])); assert ns['in_frame'](m, legs)
    n0 += 1; v0 = E-m; onc = len(legs) == ns['c_fast'](m)
    mm, L = m, legs
    for _ in range(3):
        mm, L = ns['lift'](mm, L); E2, O2 = ns['check_block'](mm, L); assert ns['in_frame'](mm, L) and E2-mm == v0
        n1 += 1
        if onc and v0 <= 2: assert len(L) == ns['c_fast'](mm); atc += 1
print("stored blocks:", n0, "lifted blocks checked:", n1, "c(m) preserved on", atc)
