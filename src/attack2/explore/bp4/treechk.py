# treechk.py: independent checker (written for bp4 from README Lemma 22.1 + the tree definition).
# Given an A = 3, q = 2 core with hub on top, build the labelling of S(J,3,M) and check:
#   * the graph is the spider S(J,3,M): centre of degree J, each leg centre-w1-w2-hub, hub has M leaves;
#   * labels are exactly 0..m (m = J(3+M)), edge lengths exactly 1..m (graceful);
#   * the centre has label 0;
#   * growth: in order of decreasing length, every edge joins the already-built tree (which starts
#     as the single vertex 0) to one new vertex.
def labelling(C, M):
    J = C["J"]; m = J * (3 + M); R = M - 2
    legs = []
    for (u1, b2, h), leaves, d in C["core"]:
        w1, w2, hub = m - u1, b2, m - h
        lv = [(m - v) if top else v for top, v in leaves]
        lv += [m - (h + d + J * t) for t in range(R)]
        legs.append((w1, w2, hub, lv))
    return m, legs


def check(C, M):
    J = C["J"]; m, legs = labelling(C, M)
    if len(legs) != J: return "nlegs"
    E = []; V = [0]
    for w1, w2, hub, lv in legs:
        if len(lv) != M: return "nleaves"
        V += [w1, w2, hub] + lv
        E += [(0, w1), (w1, w2), (w2, hub)] + [(hub, x) for x in lv]
    # distinct vertex labels covering 0..m: this also makes the drawn graph exactly the spider
    if sorted(V) != list(range(m + 1)): return "labels"
    L = sorted(abs(a - b) for a, b in E)
    if L != list(range(1, m + 1)): return "lengths"
    built = {0}
    for a, b in sorted(E, key=lambda e: -abs(e[0] - e[1])):
        ina, inb = a in built, b in built
        if ina == inb: return "growth"
        built.add(b if ina else a)
    return True


if __name__ == "__main__":
    import json, sys
    Ms = range(2, int(sys.argv[2]) + 1)
    for line in open(sys.argv[1]):
        C = json.loads(line)
        print(C["J"], all(check(C, M) is True for M in Ms))
