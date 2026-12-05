# Independent checker: builds the labelled tree S(J,2,M) from a stem list and tests the definition directly:
# (1) tree shape: centre 0 adjacent to J mids, each mid to one hub, each hub to M leaves;
# (2) labels are exactly 0..m once; (3) edge lengths are exactly 1..m once;
# (4) growth placement: taking edges longest first, the first edge places both ends and each later edge
#     has exactly one end already placed; and, separately, lengths strictly decrease along every path from 0.
def check(J, M, stems):
    m = J*(M+2)
    if len(stems) != J or any(len(l) != M for _, _, l in stems): return "shape"
    labs = [0] + [x for a, b, l in stems for x in [a, b] + list(l)]
    if sorted(labs) != list(range(m+1)): return "labels"
    E = [(0, a) for a, b, l in stems] + [(a, b) for a, b, l in stems] + [(b, x) for a, b, l in stems for x in l]
    if sorted(abs(x-y) for x, y in E) != list(range(1, m+1)): return "lengths"
    E.sort(key=lambda e: -abs(e[0]-e[1])); placed = set(E[0])
    for x, y in E[1:]:
        if (x in placed) == (y in placed): return "growth"
        placed |= {x, y}
    for a, b, l in stems:
        if not (a > abs(a-b) > max(abs(b-x) for x in l)): return "decrease"
    return "ok"
