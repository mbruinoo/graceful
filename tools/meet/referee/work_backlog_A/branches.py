"""branches.py: item 2, from the definition, with random lines (not only zigzags) as host and branches.
Form checked: r has t nodes between it and the gap; m branches of s nodes, in pairs; both branches of a pair have x nodes on the root's side and both roots on place t, or both on place t - y (y = s - x).
An odd one out needs only a graceful labelling with its root on label t."""
import random, sys
def forest(n):
    P = list(range(n))
    def f(x):
        while P[x] != x: x = P[x]
        return x
    def join(a, b):
        a, b = f(a), f(b)
        if a == b: return False
        P[a] = b; return True
    return join
def alpha(a, b):
    """random edge set on places: class A places 0..a-1, class B 0..b-1, sums 0..a+b-2 once each, a tree"""
    while True:
        J = forest(a + b); E = []
        for s in range(a + b - 1):
            c = [i for i in range(max(0, s - b + 1), min(a, s + 1))]; random.shuffle(c)
            for i in c:
                if J(i, a + s - i): E.append((i, s - i)); break
            else: break
        else: return E
def graceful(n):
    while True:
        J = forest(n); E = []
        for k in range(n - 1, 0, -1):
            c = list(range(n - k)); random.shuffle(c)
            for i in c:
                if J(i, i + k): E.append((i, i + k)); break
            else: break
        else: return E
def good(n, E):
    J = forest(n); return len(E) == n - 1 and sorted(abs(a - b) for a, b in E) == list(range(1, n)) and all(J(a, b) for a, b in E)
def build(t, s, m, near, low, pairs):
    """near = nodes of r's side outside r, low = nodes on the other side of the host; pairs = list of (x, 'low' or 'high')"""
    A = near + 1 + t; n = A + low + m * s; E = [(n - 1 - i, j) for i, j in alpha(A, low)] if low else []
    r = low + m * s + t
    for w in range(m // 2):
        x, side = pairs[w]; y = s - x; lo, hi = low + w * s, low + (m - 1 - w) * s
        for (c, o) in ((lo, hi), (hi, lo)):            # root's side of one branch in the low window, of the other in the high one
            B = alpha(x, y) if y else []               # root's side at labels 0..x-1 (side 'low') or y..s-1 ('high')
            lab = (lambda i: i, lambda j: s - 1 - j) if side == 'low' else (lambda i: s - 1 - i, lambda j: j)
            E += [(c + lab[0](i), o + lab[1](j)) for i, j in B]; E.append((c + t, r))
    if m % 2: c = low + (m // 2) * s; E += [(c + a, c + b) for a, b in graceful(s)]; E.append((c + t, r))
    return n, E
random.seed(5); cnt = notmid = unlike = 0; big = 0
for _ in range(int(sys.argv[1])):
    s = random.randint(1, 9); m = random.randint(1, 7); t = random.randrange(s); P = []
    for w in range(m // 2):
        o = [(x, 'low') for x in range(t + 1, s + 1) if x < s or s == 1] + [(x, 'high') for x in range(1, s) if t >= s - x]
        P.append(random.choice(o))
    low = random.randint(1, 5); n, E = build(t, s, m, random.randrange(4), low, P); assert good(n, E), (t, s, m, P)
    cnt += 1; big = max(big, n); unlike += len(set(P)) > 1
    for x, side in P: d = t if side == 'low' else t - (s - x); notmid += x != 2 * d + 1
print(cnt, "random cases graceful, up to", big, "nodes;", unlike, "with unlike pairs;", notmid, "pairs whose root is NOT in the middle of its side")
# the write-up's own form, literally: root's side alternately high, low; every root behind d nodes of its side
def literal(m, x, y, d, t, near, low):
    s = x + y; A = near + 1 + t; n = A + low + m * s; E = [(n - 1 - i, j) for i, j in alpha(A, low)]; r = low + m * s + t; lo, hi = low, low + m * s - 1
    for j in range(m):
        B = alpha(x, y) if y else []
        if j % 2 == 0: E += [(hi - a, lo + b) for a, b in B]; E.append((hi - d, r)); hi -= x; lo += y
        else: E += [(lo + a, hi - b) for a, b in B]; E.append((lo + d, r)); lo += x; hi -= y
    return n, E
ok = bad = 0; no = 0
for m in range(1, 7):
    for x in range(1, 7):
        for y in range(1 if x > 1 else 0, 6):
            for d in range(x):
                for t in range(0, 12):
                    g = good(*literal(m, x, y, d, t, 1, 2))
                    if x == 2 * d + 1 and t == y + d: ok += g; bad += not g
                    elif m > 1 and g: no += 1
print("write-up's form, literally: right", ok, "wrong", bad, "; right although x = 2d+1 or t = y+d is broken (m >= 2):", no)
# two examples off the middle: paths of 3 nodes hung by an END, on a single node and on an end of a third path
print("example on 7 nodes:", good(7, [(6, 0), (0, 5), (5, 1), (6, 3), (3, 2), (2, 4)]))
E = [(0, 8), (0, 7), (8, 2), (2, 6), (6, 1), (8, 5), (5, 3), (3, 4)]; print("example on 9 nodes:", good(9, E))
