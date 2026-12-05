# Referee's own checker (no code shared with the repo).
# A labelling of S(K,A,M) is given as (centre_label, stems), each stem = (path_labels[v1..vA], leaf_labels).
# growth(): bijection onto 0..m, lengths 1..m once each, longest-first each edge has exactly one seen endpoint
# (first edge joins 0 and m).
import sys

def edges_of(centre, stems):
    E = []
    for path, leaves in stems:
        prev = centre
        for x in path:
            E.append((prev, x)); prev = x
        for l in leaves:
            E.append((path[-1], l))
    return E

def growth(centre, stems, K, A, M):
    m = K * (A + M)
    if len(stems) != K: return "wrong K"
    for p, l in stems:
        if len(p) != A or len(l) != M: return "wrong shape"
    labs = [centre] + [x for p, l in stems for x in p + l]
    if sorted(labs) != list(range(m + 1)): return "not a bijection onto 0..m"
    E = edges_of(centre, stems)
    lens = sorted(abs(a - b) for a, b in E)
    if lens != list(range(1, m + 1)): return "lengths not 1..m"
    E.sort(key=lambda e: -abs(e[0] - e[1]))
    if set(E[0]) != {0, m}: return "first edge not {0,m}"
    seen = {0, m}
    for a, b in E[1:]:
        if (a in seen) == (b in seen): return "growth fails at length %d" % abs(a - b)
        seen.add(a); seen.add(b)
    return None

# formulas transcribed from REPORT.md text (A=2, stems written (mid, hub, leaves))
def fam(name, M):
    K = 4 if name.startswith("k4") else 5
    m = K * (M + 2)
    s0 = ([m - M, 0], list(range(m - M + 1, m + 1)))
    R = range
    if name == "k4_mod3":
        st = [(3*M+7, 3, [8+3*i for i in R(M)]), (3*M+6, 5, [6+3*i for i in R(M)]),
              (3*M+4, 4, [2] + [7+3*i for i in R(M-1)])]
    elif name == "k5_mod4":
        st = [(4*M+9, 8, [9+4*i for i in R(M)]), (4*M+8, 4, [6+4*i for i in R(M)]),
              (4*M+7, 5, [2] + [12+4*i for i in R(M-1)]), (4*M+6, 3, [7+4*i for i in R(M)])]
    elif name == "k5_mod4b":  # hub 8 at 4M+9, hub 5 at 4M+8, hub 3 at 4M+7, hub 4 at 4M+6
        st = [(4*M+9, 8, [9+4*i for i in R(M)]), (4*M+8, 5, [2] + [12+4*i for i in R(M-1)]),
              (4*M+7, 3, [7+4*i for i in R(M)]), (4*M+6, 4, [6+4*i for i in R(M)])]
    elif name == "k4_even":
        st = [(3*M+7, 3, list(R(M+6, 3*M+3, 2)) + [3*M+5]), (3*M+6, 5, [6] + list(R(M+7, 3*M+4, 2))),
              (3*M+4, 4, [2] + list(R(7, M+6)))]
    elif name == "k4_odd_mod3":
        st = [(3*M+7, 3, [7+3*i for i in R(M-1)] + [3*M+3]),
              (3*M+6, 4, [2] + [9+3*i for i in R(M-2)] + [3*M+5]),
              (3*M+4, 5, [6] + [8+3*i for i in R(M-1)])]
    stems = [s0] + [([a, b], c) for a, b, c in st]
    return 1, stems, K

if __name__ == "__main__":
    # self-test: checker must reject corrupted labellings
    import random
    c, st, K = fam("k4_mod3", 5)
    assert growth(c, st, K, 2, 5) is None
    rej = 0; tot = 0
    for _ in range(2000):
        labs = [c] + [x for p, l in st for x in p + l]
        i, j = random.sample(range(len(labs)), 2)
        labs[i], labs[j] = labs[j], labs[i]
        # rebuild
        it = iter(labs[1:]); st2 = []
        for p, l in st:
            st2.append(([next(it) for _ in p], [next(it) for _ in l]))
        r = growth(labs[0], st2, K, 2, 5)
        same = sorted(map(tuple, edges_of(labs[0], st2))) == sorted(map(tuple, edges_of(c, st)))
        tot += 1
        if r is not None: rej += 1
    print("random swaps rejected", rej, "/", tot, "(swaps of sibling leaves leave the tree unchanged and may pass)")
    for name, lo in [("k4_mod3", 1), ("k5_mod4", 1), ("k5_mod4b", 1), ("k4_odd_mod3", 2)]:
        bad = [M for M in range(lo, 301) if growth(*fam(name, M)[:2], fam(name, M)[2], 2, M) is not None]
        print(name, "M=%d..300 failures:" % lo, bad[:10])
    bad = [M for M in range(2, 301, 2) if growth(*fam("k4_even", M)[:2], 4, 2, M) is not None]
    print("k4_even even M=2..300 failures:", bad)
    # also what happens at small M outside stated ranges
    for name in ["k4_odd_mod3"]:
        try: print(name, "M=1:", growth(*fam(name, 1)[:2], 4, 2, 1))
        except Exception as e: print(name, "M=1 exception", e)
