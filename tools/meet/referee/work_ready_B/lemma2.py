"""Lemma 2, all lines of T' = ((A)[()]()) with v on 0, for each A: is there a leaf z of h that comes off alone, with
M and M - z both ready at p, through ANY gaps (same one or not)? Own enumeration: slots of x (leaf of v), h, p, q."""
import sys, collections
from multiprocessing import Pool
from lemmas import ports
from r5 import clean, lift
def run(A):
    n = A + 5; c = collections.Counter(); ex = None
    for x in range(1, n):
        for h in range(1, n):
            for p in range(1, n):
                if len({x, h, p}) < 3 or n - 1 not in (x, h, p): continue
                Z = [s for s in range(1, n) if s not in (x, h, p)]; zs = set(Z)
                for q in Z:
                    d = {abs(p - q)}
                    if not d <= zs: continue
                    for s in Z:
                        if s != q:
                            t = abs(h - s)
                            if t in d or t not in zs: break
                            d.add(t)
                    else:
                        E = [(0, x), (0, h), (0, p), (p, q)] + [(h, s) for s in Z if s != q]
                        P = ports(E, p); c['lines'] += 1; c['ready'] += bool(P)
                        for z in Z:
                            if z == q or not clean(E, [z]): continue
                            Q = ports(lift(E, [z]), p - (z < p)); c['clean z'] += 1
                            c['M-z ready'] += bool(Q); c['M ready'] += bool(P); c['BOTH'] += bool(P and Q)
                            H, B = h, A + 4                 # the case split of ready_B.md, section 5
                            k = sum(w < z for w in (x, h, p))
                            fam = 'B' if z > h else ('F0' if k == 0 else 'Fa' if x < z < p else 'Fb')
                            fine = {'B': (h, x, p, q) == (1, B - 1, B, 2), 'F0': h == A + 2 and B in (x, p),
                                    'Fa': h == B, 'Fb': h == A + 3 and x == B and p < z < q}[fam]
                            c['split wrong'] += not fine; c['ready outside B'] += bool(P) and fam != 'B'; c[fam] += 1
                            if fam == 'B': c['B parity wrong'] += (bool(P) != (A % 2 == 0)) + (bool(Q) != (A % 2 == 1))
                            if P and Q and ex is None: ex = (E, z, P, Q)
    return A, dict(c), ex
if __name__ == '__main__':
    with Pool(4) as pool:
        for r in pool.imap(run, range(2, int(sys.argv[1]) + 1)): print(*r, flush=True)
