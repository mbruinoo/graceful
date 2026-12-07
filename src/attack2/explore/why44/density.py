"""Exact density of the L covered by no residue class in a list (classes from cover22.py).
Classes whose modulus is a prime p > 13 not dividing any other modulus are independent;
the rest is enumerated over one period.  Usage: python3 density.py deals.txt LMIN"""
import sys, re, math, subprocess
from fractions import Fraction as F
out = subprocess.run([sys.executable, __file__.rsplit('/', 1)[0] + '/cover22.py', sys.argv[1], sys.argv[2], sys.argv[2]],
                     capture_output=True, text=True).stdout
cl = eval(re.search(r'classes \(irredundant\): (\[.*\])', out).group(1))
mods = sorted(set(d for d, r in cl))
def pf(n):
    s, p = set(), 2
    while p * p <= n:
        while n % p == 0: s.add(p); n //= p
        p += 1
    if n > 1: s.add(n)
    return s
indep = [p for p in mods if p > 13 and all(d == p or math.gcd(d, p) == 1 for d in mods)]
rest = [(d, r) for d, r in cl if d not in indep]
P = 1
for d, r in rest: P = math.lcm(P, d)
cnt = sum(1 for L in range(P) if not any(L % d == r for d, r in rest))
dens = F(cnt, P)
for p in indep:
    dens *= F(p - sum(1 for d, r in cl if d == p), p)
print("period of coupled part", P, "uncovered", cnt, "; independent primes", indep)
print("density of uncovered L =", dens, "=", float(dens))
