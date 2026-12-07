"""Try a T1-like layout for k = 6m+1 (W3 frame): t = 3m-1, B = 4m-1, R = 9m+3,
gadget rel (1, m+2, 4m+2); bottom wing m teeth m+3+2i -> m+1+i; mid P = [4m+4, 5m] with
x = X0 - i (a shifted identity core); then match p0 (and mu(p0)) and the top wing mu(teeth)
by DFS.  Prints the found beta, checked with check.py."""
import sys
from famt import legs_from
from check import is_top_block

def attempt(m, X0):
    t = 3*m-1; B = m+t; R = 3*t+6; mu = lambda r: R+1-r
    G = {1, m+2, 4*m+2}; Gfull = G | {mu(g) for g in G}
    b = {}
    for i in range(m): b[m+3+2*i] = m+1+i
    for i in range(1, m-2): b[4*m+3+i] = X0-i
    usedX = set(b.values())
    X = [x for x in range(m+1, B+1) if x not in usedX]
    if len(usedX) != len(b) or any(not (m+1 <= x <= B) for x in usedX): return None
    occ = set(Gfull) | set(b) | {mu(p) for p in b}
    for p, x in b.items():
        occ.add(p-x); occ.add(mu(p-x))
    nused = len(Gfull) + 3*len(b)
    if len(occ) != nused: return None
    free = [r for r in range(1, R+1) if r not in occ]
    # need: choose p0 in free (with mu(p0) free), then assign X to P_rest = {p0, mu(p0)} | mu(teeth)
    for p0 in free:
        q0 = mu(p0)
        if q0 not in free or q0 == p0: continue
        P = [p0, q0] + [mu(m+3+2*i) for i in range(m)]
        occ2 = occ | {p0, q0}
        if len(P) != len(X): continue
        res = dfs(P, X, occ2, mu, R)
        if res:
            bb = dict(b); bb.update(res)
            return bb
    return None

def dfs(P, X, occ, mu, R):
    P = sorted(P, reverse=True)
    asg = {}; Xs = set(X); occ = set(occ)
    def go(i):
        if i == len(P): return True
        p = P[i]
        for x in sorted(Xs, reverse=True):
            d = p-x
            if d < 1: continue
            e = mu(d)
            if d in occ or e in occ or d == e: continue
            occ.add(d); occ.add(e); Xs.discard(x); asg[p] = x
            if go(i+1): return True
            occ.discard(d); occ.discard(e); Xs.add(x); del asg[p]
        return False
    return dict(asg) if go(0) else None

if __name__ == '__main__':
    for m in range(int(sys.argv[1]), int(sys.argv[2])+1):
        out = []
        for X0 in range(m+2, 4*m+2):
            b = attempt(m, X0)
            if b:
                t = 3*m-1
                ok, why = is_top_block(m, 6*m+1, legs_from(m, t, b, 1, m+2))
                out.append((X0, ok))
        print(m, out, flush=True)
