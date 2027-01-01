"""The two sides of the inequality that proves the average statement, exactly (fractions), per pair (u, v), times n(n-1)(n-2)(n-3).
gain: lengths d >= n/2.   loss: lengths 2 <= d < n/3 (the lengths d = 1 and n/3 <= d < n/2 never lose).
python3 gainloss.py top"""
import sys
from fractions import Fraction as Q
def gain(n):
    N = n - 4
    return sum(4 * m * (m - 1) * (1 - Q(2 * (m - 2), N)) for m in range(2, n // 2 + 1))
def loss(n):
    N = n - 4; tot = Q(0)
    far = Q(2 * (N - 2), N * (N - 1) * (N - 3))                                         # both tails of x have 2 or more nodes
    near = Q(max(4 * (N - 2), (N - 1) ** 2), 2 * N * (N - 1) * (N - 2))                 # one tail is the single node u
    for d in range(2, (n - 1) // 3 + 1):
        C = [len(range(r, n, d)) for r in range(d)]
        ends = 2 * d; inner = n - ends
        for s in C:
            for a in range(1, s - 1):
                b = s - 1 - a
                if a == b == 1: continue
                p = near if min(a, b) == 1 else far
                tot += 2 * (Q(1, 2) * p * (inner - (s - 2)) + Q(1, N) * (ends - 2))
    return tot
if __name__ == "__main__":
    first = None
    for n in range(8, int(sys.argv[1]) + 1):
        g, l = gain(n), loss(n)
        if n < 24 or n % 20 == 0: print(n, "gain %.3f loss %.3f ratio %.3f" % (g, l, g / l if l else 0), "ok" if g > l else "NOT ENOUGH")
