# Referee's own code: top blocks of length-2 legs. Leg = (u inner, v outer).
def check(m, legs):
    k = len(legs)
    if k == 0: return False
    L = set(range(m+1, m+2*k+1))
    labs = [t for l in legs for t in l]
    if len(labs) != 2*k or set(labs) != L: return False
    for u, v in legs:
        if u == v: return False
        if abs(u-v) >= u: return False
    nums = [u for u, v in legs] + [abs(u-v) for u, v in legs]
    return len(set(nums)) == 2*k and set(nums) == L

def leg_sum(v, x): return (v+x, v)          # u=v+x
def leg_dif(v, x): return (v-x, v)          # u=v-x, v=u+x

def B1(m):
    legs = []
    for o in range(m+1, 3*m+2):
        if o <= 2*m: x = o+m+1
        else: x = o-m
        legs.append(leg_sum(o, x))
    return legs

def B2(m):
    X = lambda j: m+j
    Y = lambda j: 2*m+2+j
    legs = []
    for j in range(1, m+2):
        legs.append((X(j)+Y(j), X(j)))        # X_j -> Y_j ??? see below
    return legs

# NOTE on direction: "X_j points to Y_j: inner 3m+2+2j". In graph form v points to x, so
# leg has outer v=X_j, x=Y_j, u=v+x. Implement literally.
def B2(m):
    X = lambda j: m+j
    Y = lambda j: 2*m+2+j
    legs = []
    for j in range(1, m+2): legs.append(leg_sum(X(j), Y(j)))
    for j in range(1, m+1): legs.append(leg_sum(Y(j), X(j+1)))
    # closing: Y_{m+1} -> X_1 up move, inner 2m+2: v=Y, x=X_1, u=v-x
    legs.append(leg_dif(Y(m+1), X(1)))
    return legs

def B3(m, r=None):
    assert m % 2 == 1
    if r is None: r = (m+1)//2
    legs = []
    X = lambda i: m+i
    Y = lambda i: 4*m+2+i
    z = lambda c: 2*m+1+2*c
    sig = lambda c: ((c-1+r) % m)+1
    for i in range(1, m+2): legs.append(leg_sum(X(i), Y(i)))
    for j in range(1, m+2): legs.append(leg_dif(Y(j), X(m+2-j)))
    for c in range(1, m+1): legs.append(leg_sum(z(c), z(sig(c))))
    return legs

def B4(m):
    X = lambda i: m+i
    Y1 = lambda i: 5*m+1+i      # [5m+2,6m+1]
    Y2 = lambda i: 6*m+2+i      # [6m+3,7m+2]
    legs = [leg_sum(3*m+1, 3*m+1)]   # loop, inner 6m+2
    for i in range(1, m+1):
        legs.append(leg_sum(X(i), Y2(i)))
        legs.append(leg_sum(X(m+i), Y1(i)))
        legs.append(leg_dif(Y1(i), X(m+1-i)))
        legs.append(leg_dif(Y2(i), X(2*m+1-i)))
    return legs

def B5(m):
    pi = lambda i: 2*i if i <= m else 2*i-(2*m+1)
    X = lambda i: m+i
    Y = lambda j: 5*m+2+j
    legs = []
    for i in range(1, 2*m+2):
        legs.append(leg_sum(X(i), Y(2*m+2-pi(i))))
    for j in range(1, 2*m+2):
        legs.append(leg_dif(Y(j), X(pi(j))))
    return legs

def equations(legs):
    """list of (a,b,c) with a+b=c, one per leg."""
    eq = []
    for u, v in legs:
        x = abs(u-v)
        if u > v: eq.append((v, x, u))
        else: eq.append((u, x, v))
    return eq

def is_split(m, legs, T):
    return all((a > T)+(b > T) == (c > T) for a, b, c in equations(legs))

def splits(m, legs):
    k = len(legs)
    return [T for T in range(m, m+2*k+1) if is_split(m, legs, T)]

def insert_hole(m, legs, T, H):
    """H: legs of a top block at offset T (labels T+1..T+2j)."""
    j = len(H)
    sh = lambda l: l+2*j if l > T else l
    return [(sh(u), sh(v)) for u, v in legs] + list(H)

def cap(m, legs, T):
    k = len(legs)
    sh = lambda l: l+T+1 if l > T else l
    new = [(sh(u), sh(v)) for u, v in legs]
    d = m+2*k+T+2
    Xl = lambda j: T+j
    Yl = lambda j: d+j
    for j in range(1, T+2): new.append(leg_sum(Xl(j), Yl(j)))
    for j in range(1, T+1): new.append(leg_sum(Yl(j), Xl(j+1)))
    new.append(leg_dif(Yl(T+1), Xl(1)))
    return new
