# pi = nested prefix rotations (+1) on [1,M_1] < ... < [1,M_{q-1}], then one extra rotation (s,e,sgn)
import sys, itertools
from fastdesign import ok
def rot(n, s, e, sg):
    r = list(range(n + 1))
    for c in range(s, e + 1):
        r[c] = (c + 1 if c < e else s) if sg > 0 else (c - 1 if c > s else e)
    return r
def comp(f, g): return [f[g[c]] for c in range(len(g))]
q = int(sys.argv[1]); P = int(sys.argv[2])
for p in range(0, P + 1):
    n = p + q; found = None
    for Ms in itertools.combinations(range(2, n + 1), q - 1):
        base = list(range(n + 1))
        for M in Ms: base = comp(rot(n, 1, M, 1), base)
        if ok(base, n, p, q): found = (Ms, None); break
        for s in range(1, n + 1):
            for e in range(s + 1, n + 1):
                for sg in (1, -1):
                    pi = comp(rot(n, s, e, sg), base)
                    if ok(pi, n, p, q): found = (Ms, (s, e, sg)); break
                if found: break
            if found: break
        if found: break
    print(p, q, found, flush=True)
