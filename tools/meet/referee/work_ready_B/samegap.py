"""Is 'M ready at p, z clean in M, M - z ready at p' the same as 'y and z both come off alone from one line of T'?
All lines M with v on 0, deg v >= 3, p inner. Line form, and row form (T', v, p up to isomorphism)."""
import sys, collections
from lemmas import lines, ports, adj
from r5 import lift, clean
def key(A, p):
    def f(x, q): return (x == p, tuple(sorted(f(k, x) for k in A[x] if k != q)))
    return f(0, -1)
for n in range(5, int(sys.argv[1]) + 1):
    tot = diff = 0; ex = None; step, joint = set(), set()
    for E in lines(n):
        A = adj(E)
        if len(A[0]) < 3: continue
        for p in range(1, n):
            if len(A[p]) < 2: continue
            P = ports(E, p)
            if not P: continue
            for z in range(1, n):
                if len(A[z]) > 1 or (A[z][0] == 0 and len(A[0]) == 3) or (A[z][0] == p and len(A[p]) == 2) or not clean(E, [z]): continue
                M1 = lift(E, [z]); Q = ports(M1, p - (z < p))
                if not Q: continue
                tot += 1; k = key(A, p); step.add(k); ok = False
                for g in P:
                    f = lambda x: x + (x >= g)
                    if clean([(f(a), f(b)) for a, b in E] + [(g, f(p))], [f(z)]): ok = True
                if ok: joint.add(k)
                else:
                    diff += 1
                    if ex is None: ex = (E, 'p', p, 'z', z, 'ports M', P, 'ports M-z', Q)
    print(n, 'triples (M, p, z) with both ready', tot, 'no common line of T', diff, '| rows with a step', len(step), 'rows with a joint line', len(joint), ex, flush=True)
