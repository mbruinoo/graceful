"""Second program for the smallest tree lost by "hang a largest branch next": the spider with legs 2, 2, 1. Every labelling."""
import itertools

edges, n = [(0, 1), (0, 3), (0, 5), (1, 2), (3, 4)], 6
found = 0
for root in range(n):
    par, order = {root: None}, [root]
    for v in order:
        for a, b in edges:
            for p, q in ((a, b), (b, a)):
                if p == v and q not in par:
                    par[q] = v
                    order.append(q)
    size = {v: 1 for v in order}
    for v in order[:0:-1]:
        size[par[v]] += size[v]
    for lab in itertools.permutations(range(n)):
        ln = {v: abs(lab[v] - lab[par[v]]) for v in order[1:]}
        if lab[root] or len(set(ln.values())) != n - 1:
            continue
        built, ok = {root}, True
        for v in sorted(ln, key=lambda v: -ln[v]):  # longest first
            hanging = [w for w in ln if w not in built and par[w] in built]
            if v not in hanging or size[v] < max(size[w] for w in hanging):
                ok = False
                break
            built.add(v)
        found += ok
print("labellings obeying the rule:", found)
