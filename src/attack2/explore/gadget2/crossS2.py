import sys
from design import design
from design_smooth import smooth_extra
q = int(sys.argv[1]); P0 = int(sys.argv[2]); P = int(sys.argv[3])
for p in range(P0, P+1):
    n = p + q; best = None
    for c0 in range(1, n - q + 2):
        for U in range(-n, n+1):
            if not (1 <= c0 + U and c0 + q - 1 + U <= n): continue
            offs = sorted(abs(2*(2*c + U) - (2*n + 3)) for c in range(c0, c0 + q))
            if offs != list(range(1, 2*q, 2)): continue
            def ex(m, x, n, c0=c0, U=U):
                for c in range(c0, c0+q): m.Add(x[c, c+U, 1] == 1)
                smooth_extra(m, x, n)
            r = design(p, q, time=8, extra=ex)
            if isinstance(r, tuple):
                best = (c0, U, r[0]); break
        if best: break
    if best:
        c0, U, sig = best
        print(p, q, "S cols %d..%d U=%d" % (c0, c0+q-1, U), sig, "diffs", [sig[c-1]-c for c in range(1, n+1)], flush=True)
    else: print(p, q, None)
