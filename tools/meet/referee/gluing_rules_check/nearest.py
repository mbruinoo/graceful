"""Referee A, section 3: for each T on 8 nodes and each labelling f (0 on the root): fewest numbers of T that change in a labelling of T+leg;
and how often the stated one-node move is graceful, against the stated condition."""
from collections import Counter
from trees import rooted, parents, Z_list, labellings, is_graceful

C = Counter(); right = cond = both = total = 0
for t in rooted(8):
    p = parents(t); n = len(p); m = n - 1
    F = Z_list(t)
    G = list(labellings(p + [0, n], 0, range(1, m + 3), range(1, m + 3)))
    for f in F:
        C[min(sum(a != b for a, b in zip(f, g)) for g in G)] += 1
for n in range(2, 10):
    for t in rooted(n):
        p = parents(t); m = n - 1
        x, y, top = ((m // 2 + 1, m + 1, m + 2) if m % 2 == 0 else ((m + 1) // 2, m + 2, m + 1))
        for f in Z_list(t):
            u = f.index(x); g = list(f); g[u] = y
            E = [(i, p[i]) for i in range(1, n)] + [('a', 0), ('b', 'a')]
            F = dict(enumerate(g)); F['a'] = top; F['b'] = x
            ok = is_graceful(E, F)
            nb = [p[i] for i in [u] if u] + [i for i in range(1, n) if p[i] == u]
            want = u != 0 and p[u] == 0 and Counter(abs(x - f[w]) for w in nb if w != 0) == Counter(abs(y - f[w]) for w in nb if w != 0)
            assert ok == want, (t, f)
            right += ok; total += 1
print("8 nodes: fewest changed numbers:", sorted(C.items()), "sum", sum(C.values()))
print(f"one-node move, all T to 9 nodes: graceful exactly under the stated condition; {right} of {total} labellings")
