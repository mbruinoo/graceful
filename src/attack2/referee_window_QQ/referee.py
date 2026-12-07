"""Referee QQ: independent checker for top blocks, plus independent rebuilds of
family E and R3 from the text of window/REPORT.md, compared with the code."""
import sys, os
H = os.path.dirname(os.path.abspath(__file__))
W = os.path.join(H, '..', 'explore', 'window')
sys.path.insert(0, os.path.join(H, '..', 'explore', 'cpsum'))
sys.path.insert(0, W)
from cpsum import solve as cp_solve

def is_top_block(m, k, legs):
    """legs: list of (inner, outer). Definition, checked literally."""
    if len(legs) != k: return 'wrong number of legs'
    want = list(range(m+1, m+2*k+1))
    if sorted([a for a, b in legs] + [b for a, b in legs]) != want: return 'labels'
    if sorted([a for a, b in legs] + [abs(a-b) for a, b in legs]) != want: return 'inner+diff'
    for a, b in legs:
        if not (abs(a-b) < a): return 'inequality at %r' % ((a, b),)
    return None

def cp_ok(h, s, sig):
    n = 2*h+1-s; c = n+1
    T = set(range(c-h, c+h+1)) - {c-s+1+2*j for j in range(s)}
    return (len(T) == n and sorted(sig) == list(range(1, n+1))
            and sorted(sig.values()) == list(range(1, n+1))
            and sorted(i+sig[i] for i in sig) == sorted(T))

def E_mine(m, u):
    """Family E written from the report: absolute labels throughout."""
    t = 2*m+1+u; n = 2*m+1-u; base = m+t
    sig = cp_solve(m, u); assert cp_ok(m, u, sig), (m, u)
    beta = {}
    for i in range(1, u+1):
        beta[m+2*i] = m+i
        beta[3*t+1-m-2*i] = m+t+1-i
    for i in range(1, n+1):
        beta[t+u+i] = m+u+n+1-sig[i]
    assert len(beta) == t
    mu = lambda r: 3*t+1-r
    alpha = {mu(p): x for p, x in beta.items()}
    legs = []
    for p in beta:                       # difference leg: outer p, d = beta(p)
        P = base+p; legs.append((P-beta[p], P))
    for p in alpha:                      # sum leg: outer alpha(p), d = p
        P = base+p; legs.append((alpha[p]+P, alpha[p]))
    return legs

def R3_mine(m):
    K = 2*m+1
    def phi(i):
        c = i+m+1
        return (c+m+1 if c <= m else c-m) - (m+1)
    assert sorted(phi(i) for i in range(-m, m+1)) == list(range(-m, m+1))
    assert sorted(i+phi(i) for i in range(-m, m+1)) == list(range(-m, m+1))
    legs = []
    for i in range(-m, m+1):
        legs += [(3*K+i+phi(i), K+i), (6*K+i+phi(i), 2*K+i), (5*K+i+phi(i), 4*K+i)]
    return legs

if __name__ == '__main__':
    ME = int(sys.argv[1]) if len(sys.argv) > 1 else 120
    MR = int(sys.argv[2]) if len(sys.argv) > 2 else 500
    try:
        from even import E_legs; from r3 import R3_legs; code = True
    except Exception as ex:
        print('could not import window code:', ex); code = False
    nE = badE = diffE = 0
    for m in range(1, ME+1):
        for u in range(0, m+2):
            L = E_mine(m, u); nE += 1
            r = is_top_block(m, 4*m+2+2*u, L)
            if r: badE += 1; print('E FAIL', m, u, r)
            if code and sorted(L) != sorted(E_legs(m, u)): diffE += 1; print('E differs from code', m, u)
    print(f'E: {nE} blocks (m <= {ME}, 0 <= u <= m+1), failures {badE}, differ from even.py {diffE}')
    nR = badR = diffR = 0
    for m in range(1, MR+1):
        L = R3_mine(m); nR += 1
        r = is_top_block(m, 6*m+3, L)
        if r: badR += 1; print('R3 FAIL', m, r)
        if code and sorted(L) != sorted(R3_legs(m)): diffR += 1; print('R3 differs from code', m)
    print(f'R3: {nR} blocks (m <= {MR}), failures {badR}, differ from r3.py {diffR}')
