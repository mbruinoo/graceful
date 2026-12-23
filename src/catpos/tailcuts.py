"""tailcuts.py : word 0 1 0^m, last node on the middle place: in how many labellings can a spine edge be cut into an outer and an inner alpha-labelled piece, and where (c = letters before the cut)?"""
from collections import Counter
from solve import solve, tree
for m in (5, 9, 13, 17):
    w = "01" + "0" * m; L = len(w); ad, cls = tree(w); n = len(cls); f = cls.count(cls[L - 1]); S, _ = solve(w, L - 1, (f - 1) // 2); C = Counter(); k = 0; Z = Counter(); z = 0; ex = None
    for p in S:
        hit = []; loose = []
        for c in range(1, L):
            x = [u for u in range(n) if (u < c if u < L else c > 1)]; nx = len(x); E = [p[u] + p[v] for u in x for v in ad[u] if u < v and v in x]
            y = [u for u in range(n) if u not in x]; F = [p[u] + p[v] for u in y for v in ad[u] if u < v and v in y]; ny = n - nx
            if (sorted(E) == list(range(nx - 1)) and sorted(F) == list(range(nx, n - 1))) or (sorted(F) == list(range(ny - 1)) and sorted(E) == list(range(ny, n - 1))):
                solid = all(sorted(q) in (list(range(len(q))), list(range(cls.count(s) - len(q), cls.count(s)))) for s in (0, 1) for q in [[p[u] for u in x if cls[u] == s]])
                (hit if solid else loose).append(c)
                if not solid and ex is None: ex = (w, c, p)
        k += bool(hit); C.update(hit); z += bool(loose); Z.update(loose)
    print(n, "nodes:", len(S), "labellings; the two pieces are nested blocks:", k, dict(sorted(C.items())), "; each piece has a block of lengths but the places interleave:", z, dict(sorted(Z.items())), ex)
