"""Own implementation of the m = 2 (even) rule as described in topblock4/REPORT.md item 2 and the docstring
convention: class C(n): offset m, k = n - m/2 legs, top 2n, split n. Caps are my own cap_c from len2/REPORT.txt."""
import json, sys
from tb import *
import fam
sys.setrecursionlimit(10000)
Ev = json.load(open(DATA + '/bases_even.json'))
def conv(d): return {int(a): [tuple(x) for x in b] for a, b in d.items()}
def classC(m, n, memo={}):
    b = Ev[str(m)]; C = conv(b['C']); N0 = b['N0']
    if n in C: return C[n]
    assert n % 3 == 0 and n >= 3 * N0 + 3, (m, n)
    c = {3: 3, 6: 6, 0: 9}[n % 9]; n0 = (n - c) // 3
    assert n0 % 3 == 0
    return lift(classC(m, n0), n0, n0 + c - 1) + fam.cap_legs(c, n0)
def build(m, k):
    b = Ev[str(m)]; N0 = b['N0']; n = k + m // 2
    D = conv(b['direct'])
    if k in D: return D[k]
    if n % 3 == 0: return classC(m, n)
    if n % 3 == 1: return lift(classC(m, n - 1), n - 1, 1) + [(2 * n, n)]
    c = {2: 2, 5: 5, 8: 8}[n % 9]; n0 = (n - c) // 3
    assert n0 >= N0 and n0 % 3 == 0
    return lift(classC(m, n0), n0, n0 + c - 1) + fam.cap_legs(c, n0)
if __name__ == '__main__':
    K = int(sys.argv[1]); m = 2; bad = []
    for k in range(2 * m + 1, K + 1):
        try:
            L = build(m, k)
            if not (L and valid(m, L, k)): bad.append(k)
        except Exception as ex: bad.append((k, repr(ex)[:50]))
    print(f"m=2 even rule, k=5..{K}: failures {bad[:20]} ({len(bad)})")
    # class closure: every classC block has split n
    nb = [n for n in range(15, 1500, 3) if not is_split(classC(m, n), n)]
    print("class blocks C(n), n=15..1500 step 3 without split n:", nb)
