"""Which splits T (topblock2 C1) do the frame blocks have?"""
import sys
sys.path.insert(0, "../topblock2")
from construct import is_split, rotation, ladder
from frame import cp_target
from unified import blocks_from_cp
from cpobs import cp_solve
for m in range(2, 9):
    row = []
    for s in range(0, m+2):
        sig = cp_solve(m, s)
        for k, L in blocks_from_cp(m, s, sig).items():
            Ts = [T for T in range(m+1, m+2*k) if is_split(m, L, T)]
            row.append(f"k={k}:{Ts}")
    print(m, " ".join(row))
