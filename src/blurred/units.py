"""CONSTANT.md sections 1-3 on real trees: chunks, pairing into balanced units, layout from both ends.
Checks from the definition: one-to-one onto 0..n-1, the window of every edge inside a chunk, and the bound
|a+b|, |a-b| used for connecting edges.  usage: python3 units.py n D s [seed]"""
import sys, random
from chunks import tree, chunks

def units(par, s):
    n = len(par); parts, rest, _ = chunks(par, s)
    col = [0] * n
    for i in range(1, n): col[i] = 1 - col[par[i]]
    where = [-1] * n
    for c, ch in enumerate(parts):
        for u in ch: where[u] = c
    near = [set() for _ in parts]
    for i in range(1, n):
        a, b = where[i], where[par[i]]
        if a >= 0 and b >= 0 and a != b: near[a].add(b); near[b].add(a)
    sides = [sorted(([u for u in ch if col[u] == 0], [u for u in ch if col[u] == 1]), key=len) for ch in parts]
    waiting, pairs = {}, []
    for c in range(len(parts)):
        d = len(sides[c][1]) - len(sides[c][0]); w = waiting.setdefault(d, [])
        for k, o in enumerate(w):
            if o not in near[c]: pairs.append((w.pop(k), c)); break
        else: w.append(c)
    out = []
    for x, y in pairs:                      # larger class of x low, larger class of y high
        low = sides[x][1] + sides[y][0]; high = sides[x][0] + sides[y][1]
        assert len(low) == s and len(high) == s
        out.append((low, high, x, y))
    used = {u for low, high, _, _ in out for u in low + high}
    return parts, out, [u for u in range(n) if u not in used]

def layout(n, s, order, left):
    f = [None] * n
    for a, (low, high, _, _) in enumerate(order):
        for r, u in enumerate(low): f[u] = a * s + r
        for r, u in enumerate(high): f[u] = n - 1 - a * s - r
    for k, u in enumerate(left): f[u] = len(order) * s + k
    return f

if __name__ == "__main__":
    n, D, s = map(int, sys.argv[1:4]); rng = random.Random(int(sys.argv[4]) if len(sys.argv) > 4 else 1)
    par = tree(n, D, "random", rng)
    parts, U, left = units(par, s); rng.shuffle(U); f = layout(n, s, U, left)
    assert sorted(f) == list(range(n))
    slot, side, chunk = {}, {}, {}
    for a, (low, high, x, y) in enumerate(U):
        for t, group in enumerate((low, high)):
            for u in group: slot[u] = a; side[u] = t
    for c, ch in enumerate(parts):
        for u in ch: chunk[u] = c
    inside = between = 0
    for i in range(1, n):
        u, v = i, par[i]
        if u not in slot or v not in slot: continue
        L = abs(f[u] - f[v]); a, b = slot[u], slot[v]
        if chunk[u] == chunk[v]:
            assert side[u] != side[v] and n - 1 - 2*a*s - 2*s < L <= n - 1 - 2*a*s; inside += 1
        else:
            assert a != b
            if side[u] != side[v]: assert abs((n - 1 - L) - (a + b) * s) < 2 * s
            else: assert abs(L - abs(a - b) * s) < s
            between += 1
    print(f"n={n} D={D} s={s} units={len(U)} left over nodes={len(left)} edges inside chunks={inside} "
          f"between units={between}: all checks pass")
