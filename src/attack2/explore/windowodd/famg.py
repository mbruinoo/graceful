"""Family G(m, v): top block of k = 4m+3+2v legs of length 2 at offset m,
for m >= 3 and 0 <= v <= m-3 (so k = 4m+3, 4m+5, ..., 6m-3).

Frame: mirror (BB) frame of family E with a 3-cycle gadget.
  t = 2m+v, B = m+t = 3m+v, region labels B+r (r in [1, R]), R = 3t+6, mu(r) = R+1-r.
  X = [m+1, B] (outer labels; each is outer of one sum leg and d of one difference leg).
  P (relative, mu-symmetric) with beta: P -> X a bijection.  For p in P:
     difference leg: outer B+p, d = beta(p), inner B+p-beta(p);
     sum leg:        outer beta(p), d = B+mu(p), inner beta(p)+B+mu(p).
  Gadget (three sum legs): a = B+1, b = B+m+1, c = B+2m+2v+5;
     a -> b (inner a+b), b -> c (inner b+c = top), c -> a (inner c+a).
  beta:  wings  m+3+2i -> m+1+i,  5m+3v+4-2i -> 3m+v-i   (i = 0..v+1)
         core   2m+2v+5+i -> 3m-1-sigma(i)                (i = 1..n), n = 2m-v-4,
  sigma = an explicit solution of CP(m-1, v+3) (cpsum.solve)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cpsum'))
from cpsum import solve as cp_solve

def G_beta(m, v, sigma=None):
    assert m >= 3 and 0 <= v <= m-3
    t = 2*m+v; n = 2*m-v-4
    if sigma is None: sigma = cp_solve(m-1, v+3)
    b = {}
    for i in range(v+2):
        b[m+3+2*i] = m+1+i
        b[5*m+3*v+4-2*i] = 3*m+v-i
    for i in range(1, n+1):
        b[2*m+2*v+5+i] = 3*m-1-sigma[i]
    return t, b

def G_legs(m, v, sigma=None):
    t, b = G_beta(m, v, sigma)
    B = m+t; R = 3*t+6
    legs = []
    for p, x in b.items():
        legs.append((B+p-x, B+p))            # difference leg
        legs.append((x+B+R+1-p, x))          # sum leg, d = B + mu(p)
    a, bb, c = B+1, B+m+1, B+2*m+2*v+5
    legs += [(a+bb, a), (bb+c, bb), (c+a, c)]
    return legs

if __name__ == '__main__':
    from check import is_top_block
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    bad = []; cnt = 0
    for m in range(3, M+1):
        for v in range(0, m-2):
            k = 4*m+3+2*v
            ok, why = is_top_block(m, k, G_legs(m, v)); cnt += 1
            if not ok: bad.append((m, v, why))
    print(f"G(m,v): checked {cnt} blocks, 3 <= m <= {M}, 0 <= v <= m-3; failures: {bad[:10]} ({len(bad)})")
