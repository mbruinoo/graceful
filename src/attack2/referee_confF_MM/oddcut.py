"""Count (rho, m) where rho realises F(p,q) and the arcs crossing cut m are exactly the odd
arcs (the condition the referee's repaired argument shows is necessary, and impossible for p>=1)."""
import sys
from cutsearch import realisations
DMAX = int(sys.argv[1])
for p in range(0, 4):
    for q in range(1, 7):
        D = 2*(p+q)
        if D > DMAX: continue
        c = 0
        for r in realisations(p, q):
            for m in range(1, D):
                cr = [(r[a-1]-a) % 2 == 1 for a in range(1, D+1) if (a <= m < r[a-1]) or (r[a-1] <= m < a)]
                if len(cr) == 2*q and all(cr): c += 1
        print(f"p={p} q={q}: (rho,cut) with crossing arcs exactly the odd ones: {c}", flush=True)
