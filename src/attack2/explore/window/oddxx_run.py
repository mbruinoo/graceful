import sys
from oddxx import oddxx
for m in [int(a) for a in sys.argv[1:]]:
    for t in (2*m+1, 2*m+2):
        r = oddxx(m, t, 60)
        if isinstance(r, tuple):
            (x0, x1), legs = r; B = m+t+1
            O = sorted(v for u, v in legs); 
            print(m, 'k', 2*t+1, 'XX', (x0, x1), 'rel to m:', (x0-m, x1-m), 'inner rel B', x0+x1-B, flush=True)
        else: print(m, 'k', 2*t+1, r, flush=True)
