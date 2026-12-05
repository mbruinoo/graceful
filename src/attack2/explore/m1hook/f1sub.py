# H = f1 = {1,k} u [k+3,3k]; fix 1->k+1, k->k+2 and the tail [3k-r+1? ..3k] -> [3k+1..]: hub 3k-i -> 3k+1+i, i<r.
import sys
from subleafH import run
secs = float(sys.argv[1])
for J in map(int, sys.argv[2:]):
    k = J//2; r = (k-1)//2; H = [1, k] + list(range(k+3, 3*k+1))
    fixed = [(1, k+1), (k, k+2)] + [(3*k-i, 3*k+1+i) for i in range(r)]
    print(f"J={J} k={k} r={r}", run(J, H, fixed, secs), flush=True)
