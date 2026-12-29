# utest.py: the 20 rows of utable.txt tested from the definition, without any program of umin.cpp.
# A row: letters w, d, p, delta, then the places of the nodes of U = "0"+w in the order: spine node, its branch node, leaves.
import itertools
rows = [l.split() for l in open("utable.txt")]
want = {"".join(t) for k in (1, 2) for t in itertools.product("0123", repeat=k)}
assert {r[0] for r in rows} == want and len(rows) == 20
for r in rows:
    w, d, p, dl, pl = r[0], int(r[1]), int(r[2]), int(r[3]), list(map(int, r[4:]))
    side, E, sp, prev = [], [], [], None
    for i, c in enumerate("0" + w):
        s = len(side); side.append(i % 2); sp.append(s)
        if prev is not None: E.append((prev, s))
        prev = s
        if c != "0":
            m = len(side); side.append(1 - side[s]); E.append((s, m))
            for _ in range(int(c) - 1): E.append((m, len(side))); side.append(side[s])
    n = len(side); size = [side.count(0), side.count(1)]
    assert len(pl) == n
    for c in (0, 1): assert sorted(pl[v] for v in range(n) if side[v] == c) == list(range(size[c]))
    assert sorted(pl[a] + pl[b] for a, b in E) == list(range(n - 1))
    u, x = sp[0], sp[-1]
    assert pl[u] == d and size[0] - 1 - pl[u] == p and size[side[x]] - 1 - pl[x] == dl
    assert d <= 4 and p <= 4 and (dl == 0 if len(w) == 1 else dl <= 2)
print("20 rows right")
