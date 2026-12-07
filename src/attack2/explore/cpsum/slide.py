"""Slide construction for CP in (n,q) form.  q = 2Q + e, r = 2Q - 1 + 2e, p = Q + r.
sigma = low patch on [1,J'] | slide S on m full periods | reflected top patch on the last J.
Slide S (period p, phase from the start of the slide region): first Q of each period +2r, last r: -2Q.
Low patches (J' = p+u):  F(u), 0<=u<=Q :  [1,u]+r  [u+1,Q+u]+2r  [Q+u+1,2Q]+(2e-1)  [2Q+1,p+u]-2Q
                          G  (u = 2Q-1+2e): e=0: [1,Q]+r [Q+1,2Q-1]+0 [2Q,3Q-1]+2r [3Q,4Q-2]+0 [4Q-1,5Q-2]-2r
                                            e=1: [1,Q+1]+2Q [Q+2,2Q+1]-1 [2Q+2,3Q+1]+2r [3Q+2,4Q+2]+0 [4Q+3,5Q+2]-2r
Top patch T(t), -1<=t<=Q-1, J = r+1+t, in reflected coordinates x = n+1-i:
                          [1,Q-1-t]+(r+2+2t)  [Q-t,r]+(2+2t)  [r+1,r+1+t]-r
"""
from template import ok

def params(q):
    Q, e = q // 2, q % 2
    r = 2*Q - 1 + 2*e
    return Q, e, r, Q + r

def pieces_to_map(P):
    m = {}
    for a, b, d in P:
        for x in range(a, b+1): m[x] = x + d
    return m

def low_patch(q, u):
    Q, e, r, p = params(q)
    if u == 'G':
        if e == 0:
            P = [(1, Q, r), (Q+1, 2*Q-1, 0), (2*Q, 3*Q-1, 2*r), (3*Q, 4*Q-2, 0), (4*Q-1, 5*Q-2, -2*r)]
            return 5*Q-2, pieces_to_map(P)
        P = [(1, Q+1, 2*Q), (Q+2, 2*Q+1, -1), (2*Q+2, 3*Q+1, 2*r), (3*Q+2, 4*Q+2, 0), (4*Q+3, 5*Q+2, -2*r)]
        return 5*Q+2, pieces_to_map(P)
    P = [(1, u, r), (u+1, Q+u, 2*r), (Q+u+1, 2*Q, 2*e-1), (2*Q+1, p+u, -2*Q)]
    return p+u, pieces_to_map(P)

def top_patch(q, t):
    Q, e, r, p = params(q)
    P = [(1, Q-1-t, r+2+2*t), (Q-t, r, 2+2*t), (r+1, r+1+t, -r)]
    return r+1+t, pieces_to_map(P)

def build(n, q, u, t):
    """None if the lengths do not fit (m < 0 or not integral)."""
    Q, e, r, p = params(q)
    J1, low = low_patch(q, u)
    J2, top = top_patch(q, t)
    mid = n - J1 - J2
    if mid < 0 or mid % p: return None
    sig = dict(low)
    for i in range(J1+1, n-J2+1):
        x = (i - J1 - 1) % p
        sig[i] = i + 2*r if x < Q else i - 2*Q
    for x, y in top.items():
        sig[n+1-x] = n+1-y
    return sig

def choices(q):
    Q, e, r, p = params(q)
    return [(u, t) for u in list(range(0, Q+1)) + ['G'] for t in range(-1, Q)]

def find(n, q, mmin=0):
    Q, e, r, p = params(q)
    for u, t in choices(q):
        J1 = low_patch(q, u)[0]; J2 = r+1+t
        mid = n - J1 - J2
        if mid >= mmin*p and mid % p == 0:
            return (u, t, mid // p), build(n, q, u, t)
    return None, None

if __name__ == "__main__":
    import sys
    N = int(sys.argv[1])
    fails = 0; cov = 0; firstall = {}
    for q in range(2, N):
        Q, e, r, p = params(q)
        for n in range(2*q-1, N+1):
            for u, t in choices(q):
                s = build(n, q, u, t)
                if s is None: continue
                if ok(s, n, q): cov += 1; break
                else: fails += 1; print("FAIL", n, q, u, t)
    print("covered", cov, "fails", fails)
