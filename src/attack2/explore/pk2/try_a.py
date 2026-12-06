import sys; sys.path.insert(0, '../a4even'); import resP
from collections import Counter
def upper(t):
    U = {}
    def put(i, d): assert i not in U, (t, i); U[i] = d
    for i in range(1, 2*t-3): put(i, 1)
    for i in range(2*t-3, 2*t+2): put(i, 3)
    r = t % 4
    if r == 2:   top, hl = 4*t-6, 4*t-3
    elif r == 0: top, hl = 4*t-8, 4*t-7
    elif r == 1: top, hl = 4*t-11, 4*t-9
    else:        top, hl = 4*t-15, 4*t-13
    holes = [2*t+9] + list(range(2*t+17, hl+1, 8))
    put(2*t+9, -11)
    for h in holes[1:]: put(h, -12)
    for i in range(2*t+2, top+1):
        if i not in holes: put(i, 4)
    if r == 2:
        for i, d in ((4*t-4, 4), (4*t-2, 4), (4*t-5, -(4*t-5)), (4*t-1, 0), (4*t+1, -8), (4*t+3, -2)): put(i, d)
    elif r == 0:
        for i, d in ((4*t-6, 4), (4*t-4, 4), (4*t-2, 4), (4*t-5, -(4*t-5)), (4*t-3, 0), (4*t-1, 0), (4*t+1, -12), (4*t+3, -2)): put(i, d)
    elif r == 1:
        for i, d in ((4*t-10, 12), (4*t-8, 2), (4*t-7, 2), (4*t-6, 2), (4*t-5, -(4*t-5)), (4*t-4, 2), (4*t-2, 2), (4*t-3, -10), (4*t-1, -2), (4*t+1, -2), (4*t+3, -2)): put(i, d)
    elif r == 3:
        for i, d in ((4*t-14, 16), (4*t-12, 2), (4*t-11, 2), (4*t-10, 2), (4*t-9, 2), (4*t-8, 2), (4*t-7, -10), (4*t-6, 2), (4*t-4, 2), (4*t-2, 2), (4*t-5, -(4*t-5)), (4*t-3, -2), (4*t-1, -2), (4*t+1, -2), (4*t+3, -2)): put(i, d)
    return U
def pairs(k):
    t = (k-3)//4; P = []
    p = (3*k+5)//2
    P += [(h, 2*k-h) for h in range(k+1, p)] + [(h, 2*k+1-h) for h in range(p+1, 2*k)] + [(2*k+1, 1), (p, 3*k+1+2*t-1)]
    for i, d in upper(t).items(): P.append((3*k+1-i, 3*k+1+i+d))
    return sorted(P)
def check(k, P):
    hubs, need, leaves, Ls = resP.data(k)
    if Counter(h for h, f in P) != Counter(need): return "hubs"
    if sorted(f for h, f in P) != sorted(leaves): return "leaves"
    if sorted(abs(h - f) for h, f in P) != sorted(Ls): return "lengths"
    return "ok"
if __name__ == "__main__":
    for t in range(4, 60):
        k = 4*t+3
        try: print(t, k, check(k, pairs(k)))
        except AssertionError as e: print(t, k, 'assert', e)
