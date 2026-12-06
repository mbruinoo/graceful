import sys
from nested import ok_design, rot, compose
q = int(sys.argv[1]); P = int(sys.argv[2]); R = int(sys.argv[3])
for p in range(0, P+1):
    n = p + q; found = None
    ivs = [(s, e, sg) for s in range(1, n+1) for e in range(s+1, n+1) for sg in (1, -1)]
    def rec(k, pi, desc, start):
        global found
        if found: return
        if ok_design(pi, n, p, q): found = desc; return
        if k == R: return
        for i in range(start, len(ivs)):
            s, e, sg = ivs[i]
            rec(k+1, compose(rot(n, s, e, sg), pi), desc + [ivs[i]], i)
            if found: return
    rec(0, {c: c for c in range(1, n+1)}, [], 0)
    print(p, q, found, flush=True)
