"""zig.py N : S(w) = places of the last spine node reached by the rule "cut w = x|y; y a plain zigzag inside with its last node on place 0 (first node then at depth 0 of y, i.e. place Q_y - 1); x again by the rule", and by turning inside out.
Compares with everything (full).  Then: v on place 0, branches A and B of v (words read outwards): near(B) in S(A) or near(A) in S(B) (depth of v after hanging one branch on depth 0)."""
import sys
from collections import Counter, defaultdict
N = int(sys.argv[1]); sys.setrecursionlimit(10000)
def size(w): return len(w) + w.count("1")
def sides(w):
    A = [0, 0]
    for i, c in enumerate(w): A[i & 1] += 1; A[1 - (i & 1)] += c == "1"
    return A
memo = {"": 0}
def S(w):
    if w in memo: return memo[w]
    L = len(w); T = sides(w); R = (L - 1) & 1; l = T[R]; m = 1 | 1 << (l - 1); px = [0, 0]
    for c in range(1, L):
        px[(c - 1) & 1] += 1; px[c & 1] += w[c - 1] == "1"; P = (c - 1) & 1; Q = 1 - P; Qy = T[Q] - px[Q]; q = px[R]
        if q < l and 1 <= Qy <= px[P] and S(w[:c]) >> (px[P] - Qy) & 1: m |= 1 << q | 1 << (l - 1 - q)
    memo[w] = m; return m
def words(n):
    W = {0: [""], 1: ["0"]}
    for k in range(2, n + 1): W[k] = [w + "0" for w in W[k - 1]] + [w + "1" for w in W[k - 2]]
    return W
if __name__ == "__main__":
    W = words(N)
    for n in range(1, N + 1):
        nf = 0; mis = 0; tot = 0
        for w in W[n]:
            l = sides(w)[(len(w) - 1) & 1]; m = S(w); tot += l; k = l - bin(m).count("1"); mis += k; nf += k > 0
        # node v: branches outwards A,B ; words of A read inwards so that the root is the last letter
        bad = []; cnt = 0
        for a in range(1, n - 1):
            b = n - 1 - a
            if a > b: break
            for A in W[a]:
                for B in W[b]:
                    if a == b and A > B: continue
                    if len(A) + len(B) + 1 + (A[0] == "1") + (B[0] == "1") < 6: continue
                    cnt += 1; fa = sides(A)[(len(A) - 1) & 1]; na = a - fa; fb = sides(B)[(len(B) - 1) & 1]; nb = b - fb
                    if not ((na < fb and S(B) >> na & 1) or (nb < fa and S(A) >> nb & 1)): bad.append(A + "[v]" + B[::-1])
        print("n=%d: end places missed %d of %d, in %d of %d words; node v on place 0 missed %d of %d %s" % (n, mis, tot, nf, len(W[n]), len(bad), cnt, bad[:4])); sys.stdout.flush()
