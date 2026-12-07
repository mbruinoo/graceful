"""Referee XX: top blocks of length-2 legs, written from the definition.

A block is a list of legs (u, v): leg 0 -> u -> v, numbers u and |u-v|.
Valid top block at offset m with k legs:
  * labels {u, v over legs} are exactly [m+1, m+2k] (2k distinct values),
  * numbers {u} U {|u-v|} are exactly [m+1, m+2k],
  * |u-v| < u on every leg (deal order: numbers decrease outward).
"""

def check(block, m, quiet=True):
    k = len(block)
    target = list(range(m + 1, m + 2 * k + 1))
    labels = sorted([u for u, v in block] + [v for u, v in block])
    nums = sorted([u for u, v in block] + [abs(u - v) for u, v in block])
    if labels != target:
        return False, "labels"
    if nums != target:
        return False, "numbers"
    for u, v in block:
        if not (abs(u - v) < u):
            return False, "order (%d,%d)" % (u, v)
    return True, "ok"


def equations(block):
    """Each leg as a+b=c: sum leg v+x=u, difference leg u+x=v."""
    out = []
    for u, v in block:
        x = abs(u - v)
        if u > v:
            out.append((v, x, u))
        else:
            out.append((u, x, v))
    return out


def is_split(block, T):
    for a, b, c in equations(block):
        if (a > T) + (b > T) != (c > T):
            return False
    return True


def splits(block, m):
    k = len(block)
    return [T for T in range(m, m + 2 * k + 1) if is_split(block, T)]


# ---------------- families (written from the report's text) ----------------

def B1(m):  # rotation, k = 2m+1
    legs = []
    for o in range(m + 1, 3 * m + 2):
        x = o + m + 1 if o <= 2 * m else o - m
        legs.append((o + x, o))
    return legs


def B2(m):  # ladder, k = 2m+2
    X = lambda j: m + j
    Y = lambda j: 2 * m + 2 + j
    legs = []
    for j in range(1, m + 2):
        legs.append((X(j) + Y(j), X(j)))          # X_j -> Y_j (sum)
    for j in range(1, m + 1):
        legs.append((Y(j) + X(j + 1), Y(j)))      # Y_j -> X_{j+1} (sum)
    legs.append((2 * m + 2, Y(m + 1)))            # Y_{m+1} -> X_1, up move
    return legs


def B3(m, r=None):  # k = 3m+2, m odd
    if r is None:
        r = (m + 1) // 2
    X = lambda i: m + i
    Y = lambda i: 4 * m + 2 + i
    legs = []
    for i in range(1, m + 2):
        legs.append((X(i) + Y(i), X(i)))
    for j in range(1, m + 2):
        legs.append((Y(j) - X(m + 2 - j), Y(j)))
    z = lambda c: 2 * m + 1 + 2 * c
    for c in range(1, m + 1):
        s = (c - 1 + r) % m + 1
        legs.append((z(c) + z(s), z(c)))
    return legs


def B4(m):  # two strands, k = 4m+1
    X = lambda i: m + i
    Y1 = lambda i: 5 * m + 1 + i
    Y2 = lambda i: 6 * m + 2 + i
    legs = [(6 * m + 2, 3 * m + 1)]               # loop
    for i in range(1, m + 1):
        legs.append((X(i) + Y2(i), X(i)))
        legs.append((X(m + i) + Y1(i), X(m + i)))
        legs.append((Y1(i) - X(m + 1 - i), Y1(i)))
        legs.append((Y2(i) - X(2 * m + 1 - i), Y2(i)))
    return legs


def B5(m):  # sum/difference block, k = 4m+2
    X = lambda i: m + i
    Y = lambda j: 5 * m + 2 + j
    pi = lambda i: 2 * i if i <= m else 2 * i - (2 * m + 1)
    legs = []
    for i in range(1, 2 * m + 2):
        legs.append((X(i) + Y(2 * m + 2 - pi(i)), X(i)))
    for j in range(1, 2 * m + 2):
        legs.append((Y(j) - X(pi(j)), Y(j)))
    return legs


# ---------------- composition rules ----------------

def insert_hole(S, m, T, H):
    """C1: labels of S above T shifted by 2j; H (offset T, j legs) put on [T+1, T+2j]."""
    j = len(H)
    sh = lambda a: a + 2 * j if a > T else a
    return [(sh(u), sh(v)) for u, v in S] + list(H)


def cap(S, m, T):
    """C2: shift S above T by T+1, add translated ladder."""
    k = len(S)
    sh = lambda a: a + T + 1 if a > T else a
    out = [(sh(u), sh(v)) for u, v in S]
    d = m + 2 * k + T + 2
    X = lambda j: T + j
    Y = lambda j: d + j
    for j in range(1, T + 2):
        out.append((X(j) + Y(j), X(j)))
    for j in range(1, T + 1):
        out.append((Y(j) + X(j + 1), Y(j)))
    out.append((d, Y(T + 1)))
    return out


def anchor_block(m, P, pi, triples):
    """C3: pi dict on A=[m+1,m+P]; triples: dict p -> (y, kind) kind 'up' = {y,y+p,y+pi}, 'down' = {y-pi,y,y+p}."""
    legs = []
    for p, (y, kind) in triples.items():
        legs.append((y + p, p))
        legs.append((y + pi[p], y) if kind == 'up' else (y - pi[p], y))
    return legs
