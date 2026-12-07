"""Smallest L >= LMIN covered by no class of the type list (sieve in chunks).
Usage: python3 firstgap.py deals.txt LDATA LMIN LMAX"""
import sys, re, subprocess
import numpy as np
out = subprocess.run([sys.executable, __file__.rsplit('/', 1)[0] + '/cover22.py', sys.argv[1], sys.argv[2], sys.argv[2]],
                     capture_output=True, text=True).stdout
cl = eval(re.search(r'classes \(irredundant\): (\[.*\])', out).group(1))
lo, hi = int(sys.argv[3]), int(sys.argv[4])
C = 10 ** 8
found = []
for start in range(lo, hi, C):
    n = min(C, hi - start)
    arr = np.zeros(n, dtype=bool)
    for d, r in cl:
        off = (r - start) % d
        arr[off::d] = True
    idx = np.nonzero(~arr)[0]
    found += [start + int(i) for i in idx[:20 - len(found)]]
    if len(found) >= 20:
        break
print("first uncovered L in [%d,%d):" % (lo, hi), found)
