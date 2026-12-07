import sys
sys.dont_write_bytecode = True
sys.path.insert(0, "../top3c")
from chain2 import solve, show, to_legs
from check import is_block, splits
w_off = int(sys.argv[1]); tl = float(sys.argv[2])
for m in map(int, sys.argv[3:]):
    h = m + 2 if m % 2 else m + 3
    n = 2*h; w = 3*h + w_off
    def fix(M, x, sg, a, b, c, d1, d2):
        for j in range(n):
            M.Add(x[j] <= w); M.Add(x[j] + m + j + 1 > w)
    st, v = solve(m, h, tl, fix=fix)
    print(m, h, "w=", w, st, flush=True)
    if v:
        L = to_legs(m, h, *v); assert is_block(m, 3*h, L) and m+2*h in splits(m, L); show(m, h, v)
