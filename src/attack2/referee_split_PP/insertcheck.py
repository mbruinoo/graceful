"""Check hole insertion (C1) from the definition: S block at offset 1 with split T, H block at offset T."""
from splitcheck import *
cnt = bad = 0; lens = set()
HB = {}
for m, kmax in [(1, 8)]:
    for k in range(3, kmax+1):
        for S in blocks(m, k):
            for T in splits(S, m):
                if T > 4: continue
                for j in range(1, 9):
                    if (T, j) not in HB: HB[(T, j)] = blocks(T, j) if j >= 2*T+1 else []
                    for H in HB[(T, j)]:
                        R = insert(S, m, T, H); cnt += 1; lens.add(k+j)
                        if not is_block(R, m) or not is_split(R, T+2*j): bad += 1
print("insertions", cnt, "invalid", bad, "total legs seen", sorted(lens), "(6m+3 =9)")
