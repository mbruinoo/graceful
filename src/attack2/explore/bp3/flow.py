# flow.py: anchor flow table (have vs need per shift cluster) for a pin set; diagnostic.
from bp import shifts
def flow(J, P):
    k = (J - 1) // 2
    T, mult = shifts(J); left = dict(mult); M = set(range(0, 2 * J + 1)) - {1}
    for x, t in P.items(): left[t] -= 1; M.discard(x + t)
    an = lambda v, A: min(A, key=lambda a: abs(v - a * k))
    d = {a: 0 for a in (0, 2, 4)}; im = {a: 0 for a in range(5)}; sh = {a: 0 for a in (-1, 0, 1)}
    for x in range(1, 2 * J + 1):
        if x not in P: d[an(x, (0, 2, 4))] += 1
    for v in M: im[an(v, range(5))] += 1
    for t in T: sh[an(t, (-1, 0, 1))] += left[t]
    a00, a44, a22 = im[0], im[4], im[2]
    a01 = d[0] - a00; a43 = d[4] - a44; a21 = im[1] - a01; a23 = im[3] - a43
    return dict(d=d, im=im, have=sh, need=(a21 + a43, a00 + a22 + a44, a01 + a23), d2err=a21 + a22 + a23 - d[2])
