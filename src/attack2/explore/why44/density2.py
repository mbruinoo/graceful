"""Exact density of L covered by no class, for class lists with many prime moduli
(e.g. (L,3,2)).  Primes p >= 17 may be coupled to 3 only (moduli p or 3p).
Usage: python3 density2.py deals.txt LMIN"""
import sys, re, math, subprocess
import numpy as np
from fractions import Fraction as F
out = subprocess.run([sys.executable, __file__.rsplit('/', 1)[0] + '/cover22.py', sys.argv[1], sys.argv[2], sys.argv[2]],
                     capture_output=True, text=True).stdout
cl = eval(re.search(r'classes \(irredundant\): (\[.*\])', out).group(1))
small = [3, 5, 7, 11, 13]
def ppow(d, p):
    k = 1
    while d % (k * p) == 0: k *= p
    return k
M0 = 1
for d, r in cl:
    for p in small:
        M0 = math.lcm(M0, ppow(d, p))
core = [(d, r) for d, r in cl if M0 % d == 0]
rest = [(d, r) for d, r in cl if M0 % d != 0]
for d, r in rest:
    assert math.gcd(d, M0) in (1, 3), (d, r)
arr = np.zeros(M0, dtype=bool)
for d, r in core:
    arr[r::d] = True
dens = F(0)
big = sorted(set(d // math.gcd(d, 3) for d, r in rest))
for rho in range(3):
    unc = int((~arr[rho::3]).sum())
    f = F(unc, M0)
    for p in big:
        ex = set()
        for d, r in rest:
            if d == p: ex.add(r % p)
            elif d == 3 * p and r % 3 == rho: ex.add(r % p)
        f *= F(p - len(ex), p)
    dens += f
print("M0 =", M0, "; primes outside:", big)
print("density of L covered by no class:", dens, "=", float(dens))
