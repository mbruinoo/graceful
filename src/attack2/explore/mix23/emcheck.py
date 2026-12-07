"""Compare, for each m: c(m) = ceil((2+sqrt2)(2m+1)/4) (exact integer test), the least k allowed by the integer
coin bound over all (E,O) with legs of lengths 2 and 3 (kint, only for m <= MI), and k = m + O_m with
O_m = least O with 2O(O-1) >= m(m+1) (the E = m choice)."""
import sys
from math import isqrt
def cfloor(m):
    # least k with 4k-4m-2 >= sqrt(2)(2m+1):  t = 4k-4m-2 >= ceil(sqrt(2(2m+1)^2))
    s = isqrt(2*(2*m+1)**2)
    if s*s < 2*(2*m+1)**2: s += 1
    k = m + (s + 2 + 3)//4
    while k > m and 4*(k-1)-4*m-2 >= s: k -= 1
    while 4*k-4*m-2 < s: k += 1
    return k
def Om(m):
    O = (isqrt(2*m*(m+1)) + 1)//2 - 1
    O = max(O, 1)
    while 2*O*(O-1) < m*(m+1): O += 1
    return O
def kint(m):
    k = 1
    while True:
        for E in range(0, k+1):
            O = k - E
            if E + 2*O > k and 2*m*(E+2*O) <= (k-1)*(E+2*O) + E*O: return k
        k += 1
if __name__ == "__main__":
    M = int(sys.argv[1]); MI = int(sys.argv[2])
    bad1 = [m for m in range(3, M+1) if m + Om(m) != cfloor(m)]
    bad2 = [m for m in range(3, MI+1) if kint(m) != cfloor(m)]
    print("m+O_m != ceil-formula for m in [3,%d]:" % M, len(bad1), bad1[:20])
    print("integer coin bound (2,3-legs) != ceil-formula for m in [3,%d]:" % MI, bad2[:20])
