"""The explicit constants of section 7, checked arithmetically (exact integers where size matters)."""
import math, sys
from lib import qof

def constants(D, eps, gfloor=1100 ** 8):
    s = 2
    while not 40 * qof(D, s) <= eps * s: s += 1
    q = qof(D, s); cinv = 2304 * s * s * D * D
    g = max(gfloor, math.ceil(100 * cinv * math.log(100 * cinv)) ** 4)
    L0 = s * (s + 1) * (s * D + 1) + s
    K = (D + 2) * L0 + 6 * s + 10 * q * (2 + 8 * g) + 2 * s * g
    C = math.ceil(2 * K / eps)
    return s, q, cinv, g, L0, K, C

def ceil34(G):
    x = G ** 3; r = math.isqrt(math.isqrt(x))
    return r if r ** 4 >= x else r + 1

def check(D, eps, gfloor=1100 ** 8, g_override=None):
    s, q, cinv, g, L0, K, C = constants(D, eps, gfloor)
    if g_override: g = g_override
    for G in (g, g + 1, 2 * g, 10 * g, g * g, g ** 4):
        lhs = math.exp(math.log(G) / 4) / cinv
        d = 2880 * q * s * D * G ** 3                       # exact integer
        assert lhs >= 1 + math.log(d + 1), ('local lemma fails', D, eps, G)
    for M in (g + 1, 2 * g, g ** 2 + 17, 10 ** 300):        # the product of section 6
        G, prod = M, 1.0
        while G > g:
            prod *= 1 + 2 * math.exp(-math.log(G)) + 19 * math.exp(-math.log(G) / 8)
            Gn = ceil34(G); assert Gn < G and Gn ** 4 >= g ** 3; G = Gn
        assert prod <= 1.25, ('product', prod)
    assert 10 * q / s <= eps / 4 and eps / 4 * C + K <= eps * C
    return s, q, g, C

if __name__ == '__main__':
    pts = []
    for D in (2, 3, 4, 8, 32, 256):
        for eps in (1, 0.5, 0.1, 0.01, 0.001):
            s, q, g, C = check(D, eps)
            pts.append((D, eps, C))
            if D in (3, 32) and eps in (1, 0.01): print(f'D={D} eps={eps}: s={s} q={q} g~1e{math.log10(g):.0f} C~1e{math.log10(C):.0f}')
    top = max(C / (D ** 17 * eps ** -10 * math.log(2 * D / eps) ** 13) for D, eps, C in pts)
    print(f'{len(pts)} pairs (D, eps): all conditions hold;  max C / (D^17 eps^-10 ln^13(2D/eps)) = {top:.2g}')
