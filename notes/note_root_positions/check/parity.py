"""Proposition 4.1 of note.md: maximum degree 3, balance has no solution exactly for the parity property.
All degree data (a1,a2,a3), (b1,b2,b3) with both classes of at most N vertices; exact value sets by dynamic programming.  usage: parity.py N"""
import sys
N = int(sys.argv[1])
def values(cnt):                       # all values of sum deg*position over arrangements; bitmask
    c1, c2, c3 = cnt; cur = {(0, 0): 1}
    for p in range(sum(cnt)):
        nx = {}
        for (u2, u3), m in cur.items():
            for e2, e3, w in ((0, 0, p), (1, 0, 2 * p), (0, 1, 3 * p)):
                k = (u2 + e2, u3 + e3); u1 = p + 1 - sum(k)
                if k[0] <= c2 and k[1] <= c3 and u1 <= c1: nx[k] = nx.get(k, 0) | m << w
        cur = nx
    return cur[(c2, c3)]
side = {}
for a in range(1, N + 1):
    for a3 in range(a + 1):
        for a2 in range(a - a3 + 1): side.setdefault((a, a2 + 2 * a3 + 1), []).append((a - a2 - a3, a2, a3))
data = bad = none = 0; sizes = set(); memo = {}
val = lambda c: memo[c] if c in memo else memo.setdefault(c, values(c))
for (a, b), L in side.items():
    for x in L:
        for y in side.get((b, a), []):
            n = a + b; T = (n - 1) * (n - 2) // 2; vx, vy = val(x), val(y); data += 1
            ok = any(vx >> i & 1 and T >= i and vy >> (T - i) & 1 for i in range(T + 1))
            odd = lambda c: c[1] == 0
            even = lambda c: c[0] == c[2] == 0
            m = a if odd(x) else b
            pp = ((odd(x) and even(y)) or (even(x) and odd(y))) and (m * (m - 1) // 2 - n * (n - 1) // 2) % 2 == 1
            bad += ok == pp
            if not ok: none += 1; sizes.add(n)
print("degree data", data, " disagreements", bad, " without a solution", none, "on", sorted(sizes), "vertices")
