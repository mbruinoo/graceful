# Centre-at-0 growth placements of S(J,2,M) (labels 0..m, m = J(M+2)) as explicit formulas.
# Each function returns a list of stems (mid, hub, [leaves]); the centre is 0.
import re

# ---- Skolem form: an oriented Skolem sequence of order J gives a placement for every M >= 1 ----
# pairs: {i: (a, b, 'L'|'U')} with b - a = i, cells partitioning 1..2J; hub = a ('L') or b ('U'),
# first leaf at the other end; target v = b ('L') or b + i ('U'); {v} must be {J+1..2J}.
OSK_TEXT = {
 4: "1:(7,8)L 2:(3,5)L 3:(1,4)U 4:(2,6)L",
 5: "1:(9,10)L 2:(5,7)U 3:(1,4)U 4:(2,6)L 5:(3,8)L",
 9: "1:(12,13)U 2:(16,18)L 3:(14,17)L 4:(4,8)U 5:(5,10)L 6:(1,7)U 7:(2,9)U 8:(3,11)L 9:(6,15)L",
 12: "1:(23,24)L 2:(19,21)L 3:(17,20)L 4:(6,10)U 5:(7,12)U 6:(16,22)L 7:(2,9)U 8:(3,11)U 9:(5,14)U 10:(8,18)L 11:(4,15)L 12:(1,13)L",
 13: "1:(25,26)L 2:(21,23)L 3:(19,22)U 4:(20,24)L 5:(5,10)U 6:(9,15)U 7:(6,13)U 8:(3,11)U 9:(8,17)L 10:(2,12)U 11:(7,18)L 12:(4,16)L 13:(1,14)L",
 16: "1:(25,26)L 2:(28,30)L 3:(29,32)L 4:(10,14)U 5:(22,27)L 6:(13,19)U 7:(24,31)L 8:(3,11)U 9:(6,15)U 10:(2,12)U 11:(7,18)U 12:(4,16)U 13:(8,21)L 14:(9,23)L 15:(5,20)L 16:(1,17)L",
 17: "1:(33,34)L 2:(22,24)U 3:(27,30)L 4:(28,32)L 5:(26,31)L 6:(7,13)U 7:(10,17)U 8:(6,14)U 9:(3,12)U 10:(19,29)L 11:(5,16)U 12:(9,21)U 13:(2,15)U 14:(11,25)L 15:(8,23)L 16:(4,20)L 17:(1,18)L",
}
def parse_osk(t):
    return {int(i): (int(a), int(b), o) for i, a, b, o in re.findall(r'(\d+):\((\d+),(\d+)\)([LU])', t)}
def skolem_form(J, M, P):
    stems = []
    for i, (a, b, o) in P.items():
        h, first, v = (a, b, b) if o == 'L' else (b, a, b + i)
        stems.append((J*M + v, h, [first] + [v + J*t for t in range(1, M)]))
    return stems

# ---- J = 3, read off Theorem K4 (shift labels down by 1): every M >= 1 ----
def j3_k4(M):
    m = 3*M + 6
    return [(m, 2, [7 + 3*i for i in range(M)]),
            (m - 1, 4, [5 + 3*i for i in range(M)]),
            (m - 3, 3, [1] + [6 + 3*i for i in range(M - 1)])]
# ---- J = 4, read off Theorem K5 (shift down by 1): every M >= 1 (= Skolem form with J=4) ----
def j4_k5(M):
    m = 4*M + 8
    return [(4*M + 8, 7, [8 + 4*i for i in range(M)]), (4*M + 7, 3, [5 + 4*i for i in range(M)]),
            (4*M + 6, 4, [1] + [11 + 4*i for i in range(M - 1)]), (4*M + 5, 2, [6 + 4*i for i in range(M)])]
# ---- J = 6 ("hooked" family, found by the periodic search): every M >= 1 ----
def j6(M):
    T = lambda c, lo, hi: [6*t + c for t in range(lo, hi + 1)]
    return [(6*M + 12, 5, [1] + T(9, 1, M - 1)), (6*M + 11, 7, T(7, 1, M)), (6*M + 10, 8, T(4, 1, M)),
            (6*M + 9, 4, T(5, 1, M)), (6*M + 8, 9, [6] + T(8, 1, M - 1)), (6*M + 6, 3, [2] + T(6, 1, M - 1))]
# ---- J = 8, layered with two low levels (layer2.cpp, first solution): every M >= 2 ----
J8_LOW = [(8, 1, [24, 23]), (7, 3, [21, 20]), (5, 6, [17, 16]), (4, 8, [14, 3]), (6, 7, [1, 9]),
          (10, 4, [2, 12]), (13, 2, [22, 19]), (11, 5, [18, 15])]   # (hub, d, low leaves), slot e = J+k
def layered_low(J, M, low, B):
    stems = []
    for k, (h, d, lv) in enumerate(low, start=1):
        e = J + k
        stems.append((J*M + J + k, h, list(lv) + [e + J*t for t in range(B, M)]))
    return stems
def j8(M): return layered_low(8, M, J8_LOW, 2)
# ---- J = 7 ("hooked" family, found by the periodic search): every M >= 1 ----
def j7(M):
    T = lambda c, lo, hi: [7*t + c for t in range(lo, hi + 1)]
    return [(7*M + 14, 10, T(6, 1, M)), (7*M + 13, 11, [12] + T(3, 2, M)), (7*M + 12, 7, T(8, 1, M)),
            (7*M + 11, 5, [3] + T(7, 1, M - 1)), (7*M + 10, 2, T(2, 1, M)), (7*M + 9, 6, [1] + T(4, 2, M)),
            (7*M + 7, 8, [4] + T(5, 2, M))]
