"""Explicit symmetric BB families.  A family returns beta as a dict p -> x on the
relative set P subset [1,3t]; alpha(p) = beta(3t+1-p).  Legs:
  difference leg: outer e = m+t+p, d = beta(p), inner e - beta(p);
  sum leg:        outer x = alpha(p), d = e,      inner x + e."""
from core import check

def comb_piece(beta, ps, xs, L, xstep=2):
    for i in range(L): beta[ps+i] = xs + xstep*i

def legs_from(m, t, beta):
    n3 = 3*t; base = m+t; legs = []
    for p, x in beta.items():
        e = base + p
        legs.append((e - x, e))
        legs.append((beta[n3+1-p] + e, beta[n3+1-p]))
    return legs

def B5c(m):              # t = 2m+1: P = [2m+2, 4m+2]
    t = 2*m+1; b = {}
    comb_piece(b, 2*m+2, m+1, m+1)      # diffs m+1..1
    comb_piece(b, 3*m+3, m+2, m)        # diffs 2m+1..m+2
    return t, b

def BB1(m):              # t = 2m+2
    t = 2*m+2; b = {}
    comb_piece(b, 2*m+2, m+1, m+1)      # diffs [1, m+1]
    comb_piece(b, 3*m+5, m+4, m)        # diffs [m+2, 2m+1]
    b[4*m+5] = m+2                       # diff 3m+3
    return t, b

def BB3(m):              # t = 2m+4
    t = 2*m+4; b = {}
    b[m+2] = m+1                         # diff 1
    comb_piece(b, 2*m+6, m+5, m)         # diffs [2, m+1]
    comb_piece(b, 3*m+6, m+2, m+2)       # diffs [m+3, 2m+4]
    b[5*m+11] = m+3                      # diff 4m+8
    return t, b

FAMS = {'B5c': (B5c, 1), 'BB1': (BB1, 1), 'BB3': (BB3, 2)}

if __name__ == '__main__':
    import sys
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    for name, (F, m0) in FAMS.items():
        bad = []
        for m in range(m0, M+1):
            t, b = F(m)
            legs = legs_from(m, t, b)
            if len(b) != t or not check(m, 2*t, legs): bad.append(m)
        print(name, 'checked m =', m0, '..', M, 'failures:', bad)
