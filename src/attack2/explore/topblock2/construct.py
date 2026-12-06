"""Explicit top blocks for k legs of length 2 at offset m.
A leg is (inner label, outer label) = (first number, first number +- second number).
Graph form: outer o 'points to' x = |inner - o|, which is again an outer label.

  rotation(m)        k = 2m+1
  ladder(m)          k = 2m+2
  zblock(m)          k = 3m+2  (m odd)
  twostrand(m)       k = 4m+1
  sumdiff(m)         k = 4m+2
  wrap(m, hole)      k = 2m+2+j, hole = any top block at offset 2m+1 with j legs
  cap(m, legs, T)    k' -> k'+2T+2, needs a split T of the given block
"""
def rotation(m):
    legs = []
    for o in range(m+1, 3*m+2):
        x = o + m + 1 if o <= 2*m else o - m
        legs.append((o + x, o))
    return legs

def ladder_legs(x0, y0, p):
    X = lambda j: x0 + j; Y = lambda j: y0 + j
    legs = [(X(j) + Y(j), X(j)) for j in range(1, p+1)]
    legs += [(Y(j) + X(j+1), Y(j)) for j in range(1, p)]
    legs.append((Y(p) - X(1), Y(p)))
    return legs

def ladder(m):
    return ladder_legs(m, 2*m+2, m+1)

def zblock(m):
    assert m % 2 == 1
    legs = []; r = (m-1)//2
    for i in range(1, m+2):                       # X_i = m+i -> Y_i = 4m+2+i  (sum)
        legs.append((5*m+2+2*i, m+i))
    for j in range(1, m+2):                       # Y_j -> X_{m+2-j}  (difference)
        legs.append((2*m+2*j, 4*m+2+j))
    for c in range(1, m+1):                       # odd rotation on z_c = 2m+1+2c
        s = c + r + 1 if c <= r else c - r
        legs.append(((2*m+1+2*c) + (2*m+1+2*s), 2*m+1+2*c))
    return legs

def twostrand(m):
    legs = []
    for i in range(1, m+1):
        legs.append((7*m+2+2*i, m+i))             # X_i -> Y2_i = 6m+2+i
        legs.append((7*m+1+2*i, 2*m+i))           # X_{m+i} -> Y1_i = 5m+1+i
        legs.append((3*m+2*i, 5*m+1+i))           # Y1_i -> X_{m+1-i} = 2m+1-i
        legs.append((3*m+1+2*i, 6*m+2+i))         # Y2_i -> X_{2m+1-i} = 3m+1-i
    legs.append((6*m+2, 3*m+1))                   # loop
    return legs

def sumdiff(m):
    p = 2*m+1; h = m; y0 = 5*m+2
    pi = {i: (2*i if i <= h else 2*i - p) for i in range(1, p+1)}
    legs = [((m+i) + (y0+p+1-pi[i]), m+i) for i in range(1, p+1)]
    legs += [((y0+j) - (m+pi[j]), y0+j) for j in range(1, p+1)]
    return legs

def wrap(m, hole):
    j = len(hole)
    return ladder_legs(m, 2*m+2+2*j, m+1) + list(hole)

def is_split(m, legs, T):
    for u, v in legs:
        x = abs(u - v)
        if u > v:   # sum edge v + x = u
            if (v > T) + (x > T) != (u > T): return False
        else:       # difference edge: v = u + x
            if (u > T) + (x > T) != (v > T): return False
    return True

def cap(m, legs, T):
    """shift labels > T by T+1 and add the ladder X=[T+1,2T+1] above the old top"""
    assert is_split(m, legs, T)
    k = len(legs); sh = lambda z: z + (T+1 if z > T else 0)
    new = [(sh(u), sh(v)) for u, v in legs]
    return new + ladder_legs(T, m + 2*k + T + 2, T+1)

FAMILIES = {"rotation": (rotation, lambda m: 2*m+1, lambda m: True),
            "ladder": (ladder, lambda m: 2*m+2, lambda m: True),
            "zblock": (zblock, lambda m: 3*m+2, lambda m: m % 2 == 1),
            "twostrand": (twostrand, lambda m: 4*m+1, lambda m: True),
            "sumdiff": (sumdiff, lambda m: 4*m+2, lambda m: True)}

def insert_hole(m, legs, T, hole):
    """shift labels > T by 2j and put a top block at offset T (j legs) into the gap"""
    assert is_split(m, legs, T)
    j = len(hole); sh = lambda z: z + (2*j if z > T else 0)
    return [(sh(u), sh(v)) for u, v in legs] + list(hole)
