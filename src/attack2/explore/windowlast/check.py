"""Independent definition checker (windowlast). A leg is (inner, outer)."""
def check(m, k, legs):
    if len(legs) != k: return False, 'count'
    N = 2*k
    lab = bytearray(N); num = bytearray(N)
    for u, o in legs:
        for z in (u, o):
            if not (m < z <= m+N) or lab[z-m-1]: return False, ('label', z)
            lab[z-m-1] = 1
        d = abs(u-o)
        for z in (u, d):
            if not (m < z <= m+N) or num[z-m-1]: return False, ('num', z)
            num[z-m-1] = 1
        if not d < u: return False, ('d<u', u, o)
    return True, 'ok'
