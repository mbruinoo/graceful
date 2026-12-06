import sys
from cov import bases_for, thm215
from reach import reach, multisets
J, lo, H = map(int, sys.argv[1:4])
B = bases_for(J); n = 0; miss = []
for sz in multisets(J, lo, H):
    n += 1
    if not any(reach(S, b0, sz) for _, S, b0 in B): miss.append(sz)
print(f"J={J} sizes {lo}..{H}: {n} vectors, not reached {len(miss)}")
for s in miss: print("  ", s)
