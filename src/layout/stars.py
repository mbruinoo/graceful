"""k equal pieces at one node r, by rule, no search. A branch = a tree with a gap under all arcs (here zigzags), x nodes on the root's side, y on the other, root behind d nodes of its side, x = 2d + 1.
stars.py : checks from the definition."""
import random
def zigzag(high, low):
    """a random caterpillar as a zigzag on given slots (high from the top down, low from the bottom up): edges"""
    a = b = 0; E = [(high[0], low[0])]
    while a + b < len(high) + len(low) - 2:
        if b == len(low) - 1 or (a < len(high) - 1 and random.random() < .5): a += 1
        else: b += 1
        E.append((high[a], low[b]))
    return E
def profile(m, x, y, h, l):
    """m different branches with x nodes on the root's side, y on the other, put at r. Outer part: a random zigzag with h highs above r and l lows; r has y + d highs below it."""
    d = (x - 1) // 2; hs = h + 1 + y + d; n = hs + l + m * (x + y); lo, hi = l, n - hs - 1; r = n - 1 - h
    E = zigzag(list(range(n - 1, n - 1 - hs, -1)), list(range(l)))
    for j in range(m):
        a, b = (x, y) if j % 2 == 0 else (y, x); H = list(range(hi, hi - a, -1)); L = list(range(lo, lo + b)); hi -= a; lo += b
        E += zigzag(H, L); E.append(((H if j % 2 == 0 else L)[d], r))
    return n, E
def star(k, a):
    """k stars of a leaves; returns numbers: r, centres, leaves per centre"""
    s = a + 1; n = k * s + 1; lo, hi = 0, n - 1; E = []; c0 = lo; lo += 1
    for _ in range(a): E.append((c0, hi)); hi -= 1
    r = hi; hi -= 1; E.append((c0, r)); c1 = lo; lo += 1; E.append((c1, r))
    for _ in range(a): E.append((c1, hi)); hi -= 1
    cuts = []
    for j in range(k - 2):
        if j % 2 == 0:
            c = hi; hi -= 1
            for _ in range(a): E.append((c, lo)); lo += 1
        else:
            c = lo; lo += 1
            for _ in range(a): E.append((c, hi)); hi -= 1
        E.append((c, r)); cuts.append(abs(c - r))
    assert lo == hi + 1 and r == n - s
    return n, E, cuts
def good(n, E): return len(E) == n - 1 and {abs(a - b) for a, b in E} == set(range(1, n)) and {z for e in E for z in e} == set(range(n))
if __name__ == "__main__":
    c = 0
    for k in range(2, 41):
        for a in range(0, 41):
            n, E, cuts = star(k, a); assert good(n, E), (k, a); assert sorted(cuts) == [(a + 1) * i for i in range(1, k - 1)]; c += 1
    print("equal stars: all", c, "pairs k = 2..40, a = 0..40 graceful; largest n", n); print("k = 5, a = 3: cut lengths in order", star(5, 3)[2], "r on", 5 * 4 + 1 - 4)
    random.seed(1); c = 0
    for _ in range(20000):
        d = random.randrange(5); n, E = profile(random.randint(1, 9), 2 * d + 1, random.randint(1, 9), random.randrange(6), random.randint(1, 8)); assert good(n, E); c += 1
    n, E = profile(60, 3, 7, 4, 6); assert good(n, E); print("equal profiles:", c, "random cases graceful, and one with", n, "nodes")
