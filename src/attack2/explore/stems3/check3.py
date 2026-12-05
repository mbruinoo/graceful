# check3.py -- independent checker for centre-0 growth placements of S(J,A,M).
# A placement is a list of J stems, each (path, leaves): path = [v1, .., vA] (vA = hub), leaves = M labels.
# Tests the definition directly, sharing no code with the constructions:
#   (1) shape: J stems, A path vertices and M leaves each; centre label 0;
#   (2) labels are exactly 0..m once (m = J(A+M));
#   (3) edge lengths are exactly 1..m once;
#   (4) longest-first: the edge of length m has both ends new, every later edge exactly one end new;
#   (5) lengths strictly decrease along every path leaving the centre.
def check(J, A, M, stems):
    m = J * (A + M)
    if len(stems) != J: return "shape"
    for p, l in stems:
        if len(p) != A or len(l) != M: return "shape"
    labs = [0] + [x for p, l in stems for x in list(p) + list(l)]
    if sorted(labs) != list(range(m + 1)): return "labels"
    E = []
    for p, l in stems:
        q = [0] + list(p)
        E += [(q[i], q[i + 1]) for i in range(A)]
        E += [(p[-1], x) for x in l]
    if sorted(abs(a - b) for a, b in E) != list(range(1, m + 1)): return "lengths"
    E.sort(key=lambda e: -abs(e[0] - e[1]))
    placed = set(E[0])
    if placed != {0, m}: return "first"
    for a, b in E[1:]:
        if (a in placed) == (b in placed): return "growth"
        placed |= {a, b}
    for p, l in stems:
        q = [0] + list(p)
        L = [abs(q[i + 1] - q[i]) for i in range(A)]
        if any(L[i] <= L[i + 1] for i in range(A - 1)): return "decrease"
        if l and L[-1] <= max(abs(p[-1] - x) for x in l): return "decrease"
    return "ok"

if __name__ == "__main__":
    # self-test on the longstems S(3,3,M) closed form and random corruptions
    import random
    def F33(M):
        N = 3 * M + 9
        return [([N, 4, N - 5], [5, 6] + list(range(2 * M + 3, 3 * M + 1))),
                ([N - 1, 7, N - 6], list(range(9, 2 * M + 2, 2)) + [3 * M + 1, 3 * M + 2, 3 * M + 6]),
                ([N - 2, 1, N - 4], [2, 3, 8] + list(range(10, 2 * M + 3, 2)))]
    for M in range(3, 40): assert check(3, 3, M, F33(M)) == "ok", M
    bad = 0; tot = 0
    for M in range(3, 20):
        for _ in range(100):
            S = [(list(p), list(l)) for p, l in F33(M)]
            flat = [(i, 0, k) for i in range(3) for k in range(3)] + [(i, 1, k) for i in range(3) for k in range(M)]
            a, b = random.sample(flat, 2)
            if a[0] == b[0] and a[1] == b[1] == 1: continue
            x = S[a[0]][a[1]][a[2]]; y = S[b[0]][b[1]][b[2]]
            S[a[0]][a[1]][a[2]] = y; S[b[0]][b[1]][b[2]] = x
            tot += 1; bad += check(3, 3, M, S) != "ok"
    print("self-test ok; random swaps rejected:", bad, "/", tot)
