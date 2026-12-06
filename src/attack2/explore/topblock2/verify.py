"""Check every explicit construction with both checkers."""
import sys
from construct import *
from check import check
from deal_check import replay
M = int(sys.argv[1]) if len(sys.argv) > 1 else 40
ok = True; count = 0
def test(m, legs, what):
    global ok, count
    k = len(legs); a = check(m, k, legs); b = replay(m, legs); count += 1
    if a is not True or b is not True:
        ok = False; print("FAIL", what, m, k, a, b)
for m in range(1, M+1):
    for name, (f, kf, cond) in FAMILIES.items():
        if cond(m):
            L = f(m); assert len(L) == kf(m); test(m, L, name)
    # ladder wrapper around every family at offset 2m+1, and around wrapped holes
    for name, (f, kf, cond) in FAMILIES.items():
        if cond(2*m+1): test(m, wrap(m, f(2*m+1)), "wrap+" + name)
    test(m, wrap(m, wrap(2*m+1, rotation(4*m+3))), "wrap+wrap+rotation")
    # caps at splits
    for name, (f, kf, cond) in FAMILIES.items():
        if not cond(m): continue
        L = f(m); k = len(L)
        for T in range(m+1, m+2*k+1):
            if is_split(m, L, T): test(m, cap(m, L, T), f"cap{T}+{name}")
print("checked", count, "blocks, all valid" if ok else "FAILURES")
# hole insertion at the split 3m+1 of sumdiff (sum/difference wrapper) and at 2m+1 of the ladder
ok2 = True
for m in range(1, 16):
    for T, base in ((3*m+1, sumdiff(m)), (2*m+1, ladder(m))):
        for name, (f, kf, cond) in FAMILIES.items():
            if cond(T):
                L = insert_hole(m, base, T, f(T)); test(m, L, "hole")
print("after hole tests:", "all valid" if ok else "FAILURES", count)
