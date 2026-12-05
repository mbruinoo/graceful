# Independent checker: builds S(J,2,M) from a list of stems and checks the definition of a growth placement
# directly (labels a permutation of 0..m; lengths 1..m once; taking edges longest first, the first edge places
# both ends and every later edge has exactly one end already placed). Shares nothing with the search code.
import sys
from families import *
def check(J, M, stems):
    m = J*(M+2)
    if len(stems) != J or any(len(l) != M for _, _, l in stems): return "shape"
    labs = [0] + [x for a, b, l in stems for x in [a, b] + l]
    if sorted(labs) != list(range(m + 1)): return "labels"
    edges = []
    for a, b, l in stems:
        edges.append((0, a)); edges.append((a, b)); edges += [(b, x) for x in l]
    lens = sorted(abs(x - y) for x, y in edges)
    if lens != list(range(1, m + 1)): return "lengths"
    edges.sort(key=lambda e: -abs(e[0] - e[1]))
    placed = set(edges[0])
    for x, y in edges[1:]:
        if (x in placed) == (y in placed): return f"growth at length {abs(x-y)}"
        placed.add(x); placed.add(y)
    return "ok"
if __name__ == "__main__":
    Mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    tests = [("J=3 from K4", 3, 1, j3_k4), ("J=4 from K5", 4, 1, j4_k5), ("J=6 hooked", 6, 1, j6), ("J=8 layered B=2", 8, 2, j8), ("J=7 hooked", 7, 1, j7)]
    for J, t in OSK_TEXT.items():
        P = parse_osk(t); tests.append((f"J={J} Skolem form", J, 1, lambda M, J=J, P=P: skolem_form(J, M, P)))
    for name, J, M0, f in tests:
        bad = [(M, r) for M in range(M0, Mmax + 1) for r in [check(J, M, f(M))] if r != "ok"]
        print(f"{name:20s} M={M0}..{Mmax}: " + ("all pass" if not bad else f"FAIL {bad[:3]}"))
    # self-test: a random swap of two labels in different stems must be rejected
    import random; random.seed(1); rej = 0; tot = 0
    for _ in range(500):
        J = random.choice(list(OSK_TEXT)); M = random.randint(1, 8); st = [list(map(list, [[s[0]], [s[1]], s[2]])) for s in skolem_form(J, M, parse_osk(OSK_TEXT[J]))]
        flat = [(i, j, k) for i in range(J) for j in range(3) for k in range(len(st[i][j]))]
        p, q = random.sample(flat, 2)
        if p[0] == q[0] and p[1] == q[1] == 2: continue
        st[p[0]][p[1]][p[2]], st[q[0]][q[1]][q[2]] = st[q[0]][q[1]][q[2]], st[p[0]][p[1]][p[2]]
        tot += 1; rej += check(J, M, [(s[0][0], s[1][0], s[2]) for s in st]) != "ok"
    print(f"self-test: {rej}/{tot} random swaps rejected")
