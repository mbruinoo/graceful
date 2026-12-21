"""F1-type words on other cores.  Core K = C1(L-1-e) (B A p1 p3 ... p2 w) followed by e single graceful inserts of
p_{L-e}..p_{L-1} (every possible T2 gap), then a word x^u p_L x^v at one gap.  For each L lists the values v-u that
give a graceful line for u = 0..3 (so the word grows by two-leaf steps, B stays on slot 0 and the y's are free),
i.e. the parity and least size of a covered.  Usage: python3 wordscan.py LMAX E"""
import sys
from lines import tree_par, graceful
def c1(M):
    names = ['w'] + ['p%d' % i for i in range(1, M + 1)]
    N = len(names); line = [None] * N
    for i, q in enumerate(names): line[N - 1 - i // 2 if i % 2 == 0 else i // 2] = q
    return ['B', 'A'] + line
def extend(cores, v, par):
    out = []
    for c in cores:
        for g in range(len(c) + 1):
            nl = c[:g] + [v] + c[g:]
            if graceful(nl, par): out.append(nl)
    return out
def scan(L, e):
    par = tree_par(L); cores = [c1(L - 1 - e)]
    for i in range(L - e, L): cores = extend(cores, 'p%d' % i, par)
    res = set()
    for K in cores:
        for s in range(len(K) + 1):
            for dv in range(-L, L + 1):
                u0 = max(0, -dv); ok = True
                for u in range(u0, u0 + 3):
                    w = ['x%d' % i for i in range(u)] + ['p%d' % L] + ['x%d' % (u + i) for i in range(u + dv)]
                    if not graceful(K[:s] + w + K[s:], par): ok = False; break
                if ok: res.add((abs(dv) % 2, abs(dv)))
    return sorted(res)
if __name__ == "__main__":
    LM, E = int(sys.argv[1]), int(sys.argv[2])
    for L in range(4, LM + 1, 3):
        h = (L - 1) // 3; d = (h + 1) // 2
        print(L, "mod60", L % 60, "d", d, "(parity of a, least a):", scan(L, E))
