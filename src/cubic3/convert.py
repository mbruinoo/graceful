"""python3 -I convert.py < rows of the lobster work (scratch store deg4/alpha4_frozen_rows_28dec.txt.xz) > rows here.
Keeps the rows over the letters they call e d a b (ours e a b c: nothing, a leaf, a path of 2 nodes, a node with two leaves);
node order is the same, so only the letter names change."""
import sys
M = dict(zip("edab", "eabc"))
for line in sys.stdin:
    f = line.split()
    if f[0] == "B": p, w, q, nums = f[1], f[2], f[3], f[5:]
    else: p, w, q, nums = None, f[2], f[3], f[5:]
    if not all(c in M for c in w): continue
    w = "".join(M[c] for c in w)
    print("B", p, w, q, *nums) if p is not None else print("T", w, q, nums[0], *nums)
