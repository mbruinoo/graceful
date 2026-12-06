# Force S to be a diagonal segment sigma(c) = c + U on q consecutive columns; is the design feasible?
import sys
from design import design
def force_diag(m, x, n, q, c0, U):
    for c in range(c0, c0 + q):
        t = c + U
        m.Add(x[c, t, 1] == 1) if (c, t, 1) in x else m.Add(0 == 1)
P = int(sys.argv[1]); Qm = int(sys.argv[2])
for q in range(1, Qm+1):
    row = []
    for p in range(0, P+1):
        n = p + q; ok = None
        for c0 in range(1, n - q + 2):
            for U in range(-(n), n+1):
                if not (1 <= c0 + U and c0 + q - 1 + U <= n): continue
                offs = sorted(abs(2*(2*c + U) - (2*n + 3)) for c in range(c0, c0 + q))
                if offs != list(range(1, 2*q, 2)): continue
                r = design(p, q, time=5, extra=lambda m, x, n: force_diag(m, x, n, q, c0, U))
                if isinstance(r, tuple): ok = (c0, U, r[0]); break
            if ok: break
        row.append("Y" if ok else ".")
    print(q, "".join(row), flush=True)
