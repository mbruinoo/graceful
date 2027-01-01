"""python3 parity.py <merge_list binary> : does parity explain the joinings that raise the count?  The numbers on the odd-degree nodes must have a sum of fixed
parity (n(n-1)/2).  p = chance of that for random numbers.  <merge_list> is merge.cpp with one print added for every raising joining (see run.sh)."""
import subprocess, sys
from math import comb
def p(n, odd):
    o = n // 2; e = n - o; t = n * (n - 1) // 2 % 2
    return sum(comb(o, i) * comb(e, odd - i) for i in range(odd + 1) if i % 2 == t and i <= o and odd - i <= e) / comb(n, odd)
for n in (8, 9, 10, 11):
    F = [l.split() for l in subprocess.run([sys.argv[1], str(n)], capture_output=True, text=True).stdout.splitlines() if l.startswith("F")]
    d = [(p(n, int(f[4])), p(n, int(f[5])), float(f[1]), float(f[2])) for f in F]
    print(n, "raising", len(F), "| parity favours the joined tree in", sum(b > a for a, b, _, _ in d), "the other tree in", sum(b < a for a, b, _, _ in d), "| gone after dividing by p:", sum(K / b <= N / a for a, b, N, K in d))
