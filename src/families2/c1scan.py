"""C1(L-2) (the line B A p1 p3 ... p4 p2 w of families1, here mirrored: w p2 p4 ... p3 p1 A B) with p_{L-1} put in at
one gap and the word x^u p_L x^v at another gap.  For each L reports the (gap, gap, v-u) with a graceful line for
u = 0..3 (so the word grows by two-leaf steps), and the parity of a = u+v.  Usage: python3 c1scan.py LMAX"""
import sys
from lines import tree_par, graceful
def c1m(M):
    names = ['B', 'w'] + ['p%d' % i for i in range(1, M + 1)]      # zigzag of (B, w, p1..pM), B on the last slot
    N = len(names); line = [None] * N; l, r = 0, N - 1
    for i, v in enumerate(names):
        if i % 2 == 0: line[r] = v; r -= 1
        else: line[l] = v; l += 1
    line.insert(line.index('B'), 'A')                                # A next to B: ... p1 A B
    return line
def scan(L, umax=3):
    par = tree_par(L); core = c1m(L - 2); m = len(core); res = []
    for g1 in range(m + 1):
        c2 = core[:g1] + ['p%d' % (L - 1)] + core[g1:]
        for g2 in range(len(c2) + 1):
            for dv in range(-6, 7):
                ok = True
                u0 = max(0, -dv)
                for u in range(u0, u0 + umax + 1):
                    v = u + dv
                    word = ['x%d' % i for i in range(u)] + ['p%d' % L] + ['x%d' % (u + i) for i in range(v)]
                    if not graceful(c2[:g2] + word + c2[g2:], par): ok = False; break
                if ok: res.append((g1, g2, dv))
    return res
if __name__ == "__main__":
    for L in range(7, int(sys.argv[1]) + 1, 3):
        res = scan(L); h = (L - 1) // 3; d = (h + 1) // 2
        print(L, "mod60", L % 60, "d", d, "families (g1, g2, v-u):", res[:6], "a parities:", sorted({abs(r[2]) % 2 for r in res}))
