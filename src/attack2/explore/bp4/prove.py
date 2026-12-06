# prove.py: symbolic certificate that a linear block family solves the index problem for EVERY i >= 0
# (K = K0 + D*i).  All quantities are linear in i, stored as (const, slope).  For each of the five
# sets U, V_o, V_e, D_o, D_e we "walk" it: starting at the first interval's start, repeatedly take the
# unique block piece that starts exactly there (identity of linear functions), jump past it, and at the
# end of an interval of the set continue at the next interval.  If every block piece is used exactly
# once, the pieces partition the set for every i >= 0 (all piece lengths are >= 1 for i >= 0, so the
# identities give the partition with no ordering assumptions).
#   source piece of block (s, v, n): the interval [s, s+n-1]       (step 1)
#   target piece:                      [v, v+n-1]                   (step 1)
#   displacement piece:                {v-s-n+1, ..., v-s+n-1}      (step 2)
import sys, json


def L(c, s=0): return (c, s)
def add(a, b): return (a[0] + b[0], a[1] + b[1])
def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def mul(k, a): return (k * a[0], k * a[1])


def index_sets(K0, D):
    K = (K0, D)                                       # K = K0 + D i
    one = L(1)
    def iv(a, b, step=1): return (a, b, step)        # closed interval / AP with linear ends
    U = [iv(L(0), L(0)), iv(L(4), add(K, L(2))), iv(add(K, L(4)), add(mul(3, K), L(2))),
         iv(add(mul(3, K), L(4)), add(mul(4, K), L(2)))]
    Vo = [iv(L(3), L(4)), iv(add(K, L(2)), add(mul(2, K), L(1))), iv(add(mul(2, K), L(6)), add(mul(3, K), L(3)))]
    Ve = [iv(L(5), K), iv(add(mul(2, K), L(2)), add(mul(2, K), L(4))), iv(add(mul(3, K), L(4)), add(mul(4, K), L(2)))]
    # D_o = [-K, K+1] \ {1, 2-K};  D_e = [-K, K] \ {0, -3, K-2}; split by parity (D even => parity fixed)
    def split(lo, hi, holes):
        """AP pieces of step 2 for each parity class, holes removed (holes must be interior)."""
        out = []
        for par in (0, 1):
            a = lo if lo[0] % 2 == par else add(lo, L(1))
            b = hi if hi[0] % 2 == par else sub(hi, L(1))
            hs = sorted([h for h in holes if h[0] % 2 == par], key=lambda h: (h[1], h[0]))
            cur = a
            for h in hs:
                out.append(iv(cur, sub(h, L(2)), 2)); cur = add(h, L(2))
            out.append(iv(cur, b, 2))
        return out
    Do = split(mul(-1, K), add(K, L(1)), [L(1), sub(L(2), K)])
    De = split(mul(-1, K), K, [L(0), L(-3), sub(K, L(2))])
    return dict(U=U, Vo=Vo, Ve=Ve, Do=Do, De=De)


def walk(intervals, pieces, name):
    """intervals: list of (a, b, step) (order irrelevant); pieces: list of (start, length, step)."""
    pieces = list(pieces); used = [False] * len(pieces)
    # order the set's intervals by value at large i, then i = 0 (they are disjoint for all i >= 0)
    ivs = sorted(intervals, key=lambda t: (t[0][1], t[0][0]))
    for a, b, step in ivs:
        cur = a
        end = add(b, L(step))
        while cur != end:
            cand = [j for j, (st, ln, sp) in enumerate(pieces) if not used[j] and st == cur and sp == step]
            if len(cand) != 1: return f"{name}: at {cur} found {len(cand)} pieces"
            j = cand[0]; used[j] = True
            st, ln, sp = pieces[j]
            cur = add(cur, mul(sp, ln))
    if not all(used): return f"{name}: unused pieces {[pieces[j] for j in range(len(pieces)) if not used[j]]}"
    return True


def certify(fam, K0, D):
    S = index_sets(K0, D)
    src = []; tgt = {"o": [], "e": []}; dis = {"o": [], "e": []}
    for part, s, v, n, a_s, a_v, a_n in fam:
        s_, v_, n_ = (s, a_s), (v, a_v), (n, a_n)
        src.append((s_, n_, 1))
        tgt[part].append((v_, n_, 1))
        c = sub(v_, s_)
        lo = add(sub(c, n_), L(1))
        dis[part].append((lo, n_, 2))
    res = [walk(S["U"], src, "U"), walk(S["Vo"], tgt["o"], "Vo"), walk(S["Ve"], tgt["e"], "Ve"),
           walk(S["Do"], dis["o"], "Do"), walk(S["De"], dis["e"], "De")]
    return res


if __name__ == "__main__":
    D = json.load(open(sys.argv[1])); fam = [tuple(f) for f in D["blocks"]]
    print(certify(fam, D["K0"], D["D"]))
