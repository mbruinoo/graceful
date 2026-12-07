"""Referee's own implementations of H_2, H_5, H_8 and of the offset-0 caps (transcribed from the TEXT of
src/rules/len2/REPORT.txt, not from rule.py)."""
from tb import graph_to_legs, valid, is_split, lift

def H2(T):
    """ladder at offset T (topblock2 B2 with m=T): X_j=T+j, Y_j=2T+2+j"""
    X = lambda j: T + j; Y = lambda j: 2 * T + 2 + j
    L = [(X(j) + Y(j), X(j)) for j in range(1, T + 2)]          # X_j -> Y_j, inner X_j+Y_j
    L += [(Y(j) + X(j + 1), Y(j)) for j in range(1, T + 1)]     # Y_j -> X_{j+1}
    L.append((2 * T + 2, Y(T + 1)))                             # closing difference leg, inner 2T+2, x = X_1 = T+1
    return L

CAP = {
 3: dict(beta=0,  g=1, J0=0, J1=0, small=[], cross=[(1,2)], bottom=[], top=[]),
 6: dict(beta=0,  g=3, J0=1, J1=2, small=[(1,3)], cross=[(1,5)], bottom=[(1,2),(1,4)], top=[(1,1),(2,2),(2,3),(1,5)]),
 9: dict(beta=-1, g=7, J0=5, J1=5, small=[(1,4),(1,6)], cross=[(3,6)],
         bottom=[(1,3),(1,4),(4,2),(5,2),(3,5),(2,7),(2,8),(3,9),(4,10),(5,11)],
         top=[(1,-2),(1,0),(4,-1),(2,3),(5,1),(5,2),(4,4),(3,6),(2,8),(3,8)]),
 2: dict(beta=0,  g=1, J0=0, J1=1, small=[], cross=[], bottom=[], top=[(1,1)], diff=('top',1,1)),
 5: dict(beta=0,  g=3, J0=1, J1=2, small=[(1,3)], cross=[], bottom=[(1,2),(1,4)], top=[(1,1),(2,2),(2,3)], diff=('top',1,1)),
 8: dict(beta=-2, g=7, J0=5, J1=5, small=[(1,3)], cross=[(3,5)],
         bottom=[(2,2),(3,2),(5,1),(1,6),(1,7),(4,5),(3,8),(4,9),(5,10)],
         top=[(1,-3),(1,-1),(4,-2),(2,2),(5,0),(5,1),(4,3),(3,5),(2,7),(3,7)], diff=('bottom',2,4)),
}
SMALL = {
 (6,0):"5+7 3+8 2+8 2+7 1+5 1+3",
 (9,0):"8+10 6+11 6+10 4+11 2+12 1+12 1+8 3+4 2+3",
 (9,3):"11+25 13+22 10+24 11+22 7+25 10+21 6+24 9+20 7+21 8+19 6+20 4+19 5+13 5+9 4+8",
 (9,6):"18+36 17+35 17+36 18+33 15+35 14+34 13+33 12+32 11+31 10+30 15+34 19+28 14+31 11+32 12+29 9+30 8+29 10+28 7+9 7+13 8+19",
 (5,0):"5+5 3+6 4+4 1+6 3-1",
 (8,0):"8+8 5+10 5+9 4+9 6+6 1+10 3+4 3-1",
 (8,3):"17+17 13+20 11+21 7+24 8+22 7+22 4+24 6+21 6+20 12+13 11+12 9+10 8+10 9-4",
 (8,6):"26+26 19+32 19+31 18+31 12+36 11+36 9+37 11+34 7+37 9+34 10+32 13+28 13+27 12+27 10+28 17+18 16+17 14+16 14+15 15-7",
}
def capedges(c, n):
    if (c, n) in SMALL:
        out = []
        for tok in SMALL[(c, n)].split():
            ch = '-' if '-' in tok else '+'
            a, b = tok.split(ch); out.append((int(a), int(b), ch))
        return out
    D = CAP[c]; h = n + (c + 1) // 3; J0, J1, beta, g = D['J0'], D['J1'], D['beta'], D['g']
    lo = lambda v: n + v
    hi = lambda j: 3 * n + c + j
    E = [(lo(a), lo(b), '+') for a, b in D['small']]
    E += [(lo(p), lo(n + q), '+') for p, q in D['cross']]
    E += [(lo(v), hi(j), '+') for j, v in D['bottom']]
    E += [(lo(n + v), hi(h - J1 + j), '+') for j, v in D['top']]
    for j in range(J0 + 1, h - J1 + 1):
        E += [(lo(j + beta), hi(j), '+'), (lo(j + beta + g), hi(j), '+')]
    if 'diff' in D:
        side, j, v = D['diff']
        E.append((hi(j) if side == 'bottom' else hi(h - J1 + j), lo(v), '-'))
    return E

def cap_labels(c, n):
    dd = c - 1
    return list(range(n + 1, 2 * n + dd + 1)) + list(range(3 * n + dd + 1, 6 * n + 2 * c + 1))

def cap_legs(c, n):
    return graph_to_legs(capedges(c, n))

def cap_ok(c, n):
    L = cap_legs(c, n)
    if not L: return False
    tgt = cap_labels(c, n)
    lab = sorted([u for u, v in L] + [v for u, v in L]); num = sorted([u for u, v in L] + [abs(u - v) for u, v in L])
    return lab == tgt and num == tgt and all(0 < abs(u - v) < u for u, v in L)

def H5(T):
    """cap_5(T) with its high part (labels > 2T+4) moved down by T so that it sits next to the low part"""
    L = cap_legs(5, T)
    if L is None: return None
    dd = 4
    f = lambda z: z - T if z > 2 * T + dd else z
    return [(f(u), f(v)) for u, v in L]

def H8(T):
    """H_8 from the text of topblock4/REPORT.md, L3. X_v = T+v."""
    X = lambda v: T + v
    E = []
    Y = lambda i: 2 * T + 9 + i
    for i in range(1, T):
        E.append((Y(i), X(i + 2), '+')); E.append((Y(i), X(i + 7), '+'))
    E.append((2 * T + 3, T + 1, '-'))               # difference edge, o* = 2T+3, x* = T+1, label T+2
    E.append((T + 1, T + 6, '+'))                   # low edge, label 2T+7
    for a, b in [(T+3, 2*T+8), (2*T+8, T+4), (T+5, 2*T+9), (2*T+9, T+7),
                 (2*T+2, 3*T+9), (3*T+9, 2*T+4), (2*T+5, 3*T+10), (3*T+10, 2*T+6)]:
        E.append((a, b, '+'))
    return graph_to_legs(E)

def H(c, T):
    return {2: H2, 5: H5, 8: H8}[c](T)
