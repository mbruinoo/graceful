# cert.py: independent certificate for a linear block family of the bp4 index problem.
#   A family (K0, D, blocks) gives, at K = K0 + D*i, the reversal blocks
#   (part, s + a_s i, v + a_v i, n + a_n i):  u = s'+j  ->  v'+n'-1-j   (j = 0..n'-1).
#   (1) symbolic: every quantity is a pair (c, a) = c + a*i.  For each of the five sets
#       U, V_o, V_e, D_o, D_e the pieces are chained: a piece must start exactly (as a linear form)
#       where the previous one ended + step, beginning at an interval start and finishing exactly at
#       the interval end.  Identities of linear forms hold for every i >= 0; all piece lengths are
#       >= 1 at i = 0 and have slope >= 0.  So the pieces partition each set for every i >= 0.
#   (2) brute force: expand and compare multisets for i = 0..imax.
# usage: python3 cert.py FAMILY.json [imax]
import sys, json


def sets_num(K):
    U = [0] + list(range(4, K + 3)) + list(range(K + 4, 3 * K + 3)) + list(range(3 * K + 4, 4 * K + 3))
    Vo = [3, 4] + list(range(K + 2, 2 * K + 2)) + list(range(2 * K + 6, 3 * K + 4))
    Do = sorted(set(range(-K, K + 2)) - {1, 2 - K})
    Ve = list(range(5, K + 1)) + [2 * K + 2, 2 * K + 3, 2 * K + 4] + list(range(3 * K + 4, 4 * K + 3))
    De = sorted(set(range(-K, K + 1)) - {0, -3, K - 2})
    return dict(U=U, Vo=Vo, Do=Do, Ve=Ve, De=De)


def sets_sym(K0, D):
    k = lambda a, b: (a * K0 + b, a * D)          # a*K + b as a linear form in i
    U = [(k(0, 0), k(0, 0), 1), (k(0, 4), k(1, 2), 1), (k(1, 4), k(3, 2), 1), (k(3, 4), k(4, 2), 1)]
    Vo = [(k(0, 3), k(0, 4), 1), (k(1, 2), k(2, 1), 1), (k(2, 6), k(3, 3), 1)]
    Ve = [(k(0, 5), k(1, 0), 1), (k(2, 2), k(2, 4), 1), (k(3, 4), k(4, 2), 1)]

    def holed(lo, hi, holes):          # step-2 progressions of [lo, hi] minus holes, by parity
        out = []
        for par in (0, 1):
            a = lo if lo[0] % 2 == par else (lo[0] + 1, lo[1])
            b = hi if hi[0] % 2 == par else (hi[0] - 1, hi[1])
            cur = a
            for h in sorted([h for h in holes if h[0] % 2 == par], key=lambda h: (h[1], h[0])):
                out.append((cur, (h[0] - 2, h[1]), 2)); cur = (h[0] + 2, h[1])
            out.append((cur, b, 2))
        return [p for p in out if not (p[0][1] == p[1][1] and p[1][0] < p[0][0])]  # drop empty
    Do = holed(k(-1, 0), k(1, 1), [k(0, 1), k(-1, 2)])
    De = holed(k(-1, 0), k(1, 0), [k(0, 0), k(0, -3), k(1, -2)])
    assert D % 2 == 0, "parity classes of D_o, D_e need an even step"
    return dict(U=U, Vo=Vo, Ve=Ve, Do=Do, De=De)


def chain(intervals, pieces):
    pieces = list(pieces); used = [False] * len(pieces)
    for a, b, st in intervals:
        cur = a; end = (b[0] + st, b[1])
        while cur != end:
            c = [j for j, (s0, ln, sp) in enumerate(pieces) if not used[j] and s0 == cur and sp == st]
            if len(c) != 1: return False
            used[c[0]] = True; s0, ln, sp = pieces[c[0]]
            cur = (cur[0] + sp * ln[0], cur[1] + sp * ln[1])
    return all(used)


def symbolic(F):
    K0, D = F["K0"], F["D"]; S = sets_sym(K0, D)
    pc = {k: [] for k in S}
    for p, s, v, n, a_s, a_v, a_n in F["blocks"]:
        if n < 1 or a_n < 0: return "bad length"
        pc["U"].append(((s, a_s), (n, a_n), 1))
        pc["V" + p].append(((v, a_v), (n, a_n), 1))
        pc["D" + p].append(((v - s - n + 1, a_v - a_s - a_n), (n, a_n), 2))
    return {k: chain(S[k], pc[k]) for k in S}


def brute(F, imax):
    bad = []
    for i in range(imax + 1):
        K = F["K0"] + F["D"] * i; S = sets_num(K)
        got = {k: [] for k in S}
        for p, s, v, n, a_s, a_v, a_n in F["blocks"]:
            s, v, n = s + a_s * i, v + a_v * i, n + a_n * i
            for j in range(n):
                u = s + j; w = v + n - 1 - j
                got["U"].append(u); got["V" + p].append(w); got["D" + p].append(w - u)
        if any(sorted(got[k]) != sorted(S[k]) for k in S): bad.append(K)
    return bad


if __name__ == "__main__":
    F = json.load(open(sys.argv[1])); imax = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    print("family", sys.argv[1], "K = %d + %d i" % (F["K0"], F["D"]), "blocks", len(F["blocks"]))
    print("symbolic:", symbolic(F))
    print("brute force i = 0..%d, failures:" % imax, brute(F, imax))
