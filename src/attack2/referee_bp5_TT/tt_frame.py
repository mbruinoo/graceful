# Referee TT: brute-force check of the frame lemmas (bp5 Lemma F2 for J = 4K+2, bp4 Lemma F for
# J = 4K+3) and of the index sets in tt_sets.py, derived here from the cells, for K in a range.
import sys
from tt_sets import concrete
from tt_tree import top

def frame(kind, K):
    k = 2 * K + 1
    if kind == "J2":
        J = 2 * k; Q = 4 * k - 5
        fr = [((6, 8), -6), ((7, k + 5), k - 3), ((k + 4, 4 * k - 4), -(k - 2))]
    else:
        J = 2 * k + 1; Q = 3 * k + 4
        fr = [((6, 8), -6), ((7, k + 7), k - 5), ((k + 6, 3 * k + 5), -(k - 4))]
    return J, Q, fr

def check(kind, K):
    J, Q, fr = frame(kind, K)
    N = 2 * J
    H, e, fl = top(J)
    T = set(h - J for h in H); assert 0 in T and 1 in T
    used = {3, 4, 5, Q} | {x for c, t in fr for x in c}
    assert len(used) == 4 + 6
    rest = sorted(set(range(1, N + 1)) - used)
    # dominoes: rest must split into (odd, odd+1)
    assert len(rest) % 2 == 0 and all(rest[2*j] % 2 == 1 and rest[2*j+1] == rest[2*j] + 1 for j in range(len(rest)//2))
    U = [(rest[2*j] - 1) // 2 for j in range(len(rest)//2)]
    npairs = len(U) + len(fr)
    assert npairs == J - 2
    mins = sorted([3, Q] + [min(c) for c, t in fr] + [2*u + 1 for u in U])
    assert mins == sorted({1, 3, 6} | set(range(7, 2 * J, 2))), "B != B0"
    fsh = [t for c, t in fr]
    assert len(set(fsh)) == 3 and set(fsh) <= T - {0, 1}
    img = {3, 4, 5, Q + 1} | {x + t for c, t in fr for x in c}
    assert len(img) == 10 and img <= ({0} | set(range(2, N + 1)))
    Mp = sorted(({0} | set(range(2, N + 1))) - img)
    # runs of M' even, so targets forced; split by parity of start
    runs = []; a = Mp[0]; prev = a
    for x in Mp[1:] + [None]:
        if x is None or x != prev + 1: runs.append((a, prev)); a = x
        prev = x if x is not None else prev
    assert all((b - a + 1) % 2 == 0 for a, b in runs)
    Vo = sorted(y // 2 for a, b in runs for y in range(a, b, 2) if a % 2 == 0)
    Ve = sorted((y - 1) // 2 for a, b in runs for y in range(a, b, 2) if a % 2 == 1)
    rem = sorted(T - {0, 1} - set(fsh))
    Do = sorted((t + 1) // 2 for t in rem if t % 2)
    De = sorted(t // 2 for t in rem if t % 2 == 0)
    S = concrete(kind, K)
    assert sorted(U) == S["U"] and Vo == S["Vo"] and Ve == S["Ve"] and Do == S["Do"] and De == S["De"], "index sets differ"
    return True

if __name__ == "__main__":
    Kmax = int(sys.argv[1])
    for kind, K1 in (("J2", 3), ("J3", 4)):
        bad = []
        for K in range(K1, Kmax + 1):
            try: check(kind, K)
            except AssertionError as ex: bad.append((K, str(ex)))
        print(kind, f"K = {K1}..{Kmax}", "bad =", bad[:5])
    for kind, K in (("J2", 2), ("J3", 3)):
        try: check(kind, K); print(kind, "K =", K, "passes")
        except Exception as ex: print(kind, "K =", K, "fails:", repr(ex))
