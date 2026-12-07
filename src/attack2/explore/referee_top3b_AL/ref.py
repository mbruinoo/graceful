#!/usr/bin/env python3
"""Referee AL: independent rebuild of top3b families from the written formulas, checked from the
definition.  A top block at offset m: k legs (x1,x2,x3) from centre 0; labels = [m+1, m+3k] once;
lengths x1, |x1-x2|, |x2-x3| = [m+1, m+3k] once; strictly decreasing along each leg."""
import sys, itertools
sys.dont_write_bytecode = True

def ok(legs, m):
    k = len(legs); I = list(range(m + 1, m + 3 * k + 1))
    labs = sorted(v for l in legs for v in l)
    if labs != I: return "labels"
    lens = []
    for a, b, c in legs:
        L = (a, abs(a - b), abs(b - c))
        if not (L[0] > L[1] > L[2] > 0): return "order"
        lens += L
    if sorted(lens) != I: return "lengths"
    return None

def O(m, t):
    L = [(6*m+3+5*t-i, m+t+i, 4*m+2+3*t-i) for i in range(1, m+1)]
    L += [(7*m+2+6*t-i, 2*m+2+2*t+i, 5*m+1+4*t-i) for i in range(1, m+t)]
    L += [(5*m+4*t+1+j, 2*m+2*t+2-j, m+j) for j in range(1, t+1)]
    L += [(7*m+6*t+2, 2*m+2*t+2, 5*m+4*t+1), (7*m+6*t+3, 2*m+t+1, 5*m+5*t+2)]
    return L

def L4(m):
    L = [(5*m+9+2*i, m+2+i, 4*m+7-i) for i in range(1, m+1)]
    L += [(5*m+8+2*i, 2*m+4+i, 5*m+8-i) for i in range(1, m+1)]
    return L + [(7*m+11, 4*m+7, 3*m+6), (5*m+9, m+2, 5*m+8), (7*m+10, 3*m+5, 2*m+3), (7*m+12, 2*m+4, m+1)]

def L6(m):
    L = [(5*m+14+2*i, m+2+i, 4*m+8-i) for i in range(1, m+1)]
    L += [(5*m+13+2*i, 2*m+4+i, 5*m+13-i) for i in range(1, m+2)]
    return L + [(4*m+11, 3*m+6, 2*m+3), (7*m+16, 4*m+10, 5*m+14), (5*m+13, m+1, 4*m+9),
                (7*m+17, 4*m+8, 3*m+7), (7*m+18, 2*m+4, m+2)]

def L8(m):
    L = [(5*m+19+2*i, 2*m+6+i, 5*m+15-i) for i in range(1, m+1)]
    L += [(5*m+16+2*i, m+2+i, 4*m+10-i) for i in range(1, m+3)]
    return L + [(7*m+22, 4*m+12, 5*m+19), (7*m+23, 4*m+11, 5*m+16), (5*m+17, 2*m+6, 3*m+7),
                (7*m+21, 4*m+13, 5*m+15), (4*m+14, m+1, 4*m+10), (7*m+24, 2*m+5, m+2)]

def F1(m):
    # README section 15, stacking closed form with t = m, L = 3, k = 2m+1; the closed form
    # gives the LENGTHS m+2k+s (up), m+k+u(s) (down), m+u(s) (up)
    k = 2*m+1; u = lambda s: 2*s if s <= m else 2*s - k
    out = []
    for s in range(1, k+1):
        x1 = m+2*k+s; x2 = x1-(m+k+u(s)); x3 = x2+(m+u(s)); out.append((x1, x2, x3))
    return out

def odd_block(M, k):   # odd k >= 2M+1 at offset M
    return F1(M) if k == 2*M+1 else O(M, (k-2*M-1)//2)

def stacked(m, k):     # even k >= 16m+8
    top = k - (2*m+1); assert top % 2 == 1 and top >= 2*(7*m+3)+1
    return F1(m) + odd_block(7*m+3, top)

def fatten(legs, mu, h):
    w = 2*h+1; d = lambda x: -x-h if x <= 0 else h+1-x
    return [(w*a+i, w*b+d(i), w*c+d(d(i))) for a, b, c in legs for i in range(-h, h+1)]

def search(m, k, first=True):
    """Exhaustive backtracking: assign legs in decreasing order of the largest unused label as x1?
    Simple: choose legs by smallest unused label as a vertex.  Returns list of blocks (or first)."""
    I = set(range(m+1, m+3*k+1)); sols = []
    def rec(labs, lens, legs):
        if not labs:
            sols.append(list(legs)); return first
        x = max(labs)  # largest unused label: it is x1 or x2 or x3 of some leg
        for a in labs:
            for b in labs:
                if b == a: continue
                for c in labs:
                    if c in (a, b) or x not in (a, b, c): continue
                    L = (a, abs(a-b), abs(b-c))
                    if not (L[0] > L[1] > L[2] > 0) or len(set(L)) < 3: continue
                    if not all(v in lens for v in L): continue
                    if legs and (a, b, c) < legs[-1] and x == max(legs[-1]): pass
                    legs.append((a, b, c))
                    if rec(labs - {a, b, c}, lens - set(L), legs): return True
                    legs.pop()
        return False
    rec(frozenset(I), frozenset(I), [])
    return sols

if __name__ == "__main__":
    bad = []
    # (O)
    n = 0
    for m in range(0, 151):
        for t in range(1, 151):
            r = ok(O(m, t), m); n += 1
            if r or len(O(m, t)) != 2*m+1+2*t: bad.append(("O", m, t, r))
    print("O: m<=150, t<=150:", n, "blocks, bad:", [b for b in bad if b[0] == "O"][:5])
    n = 0
    for m in range(0, 61):
        for t in range(1, 7*m+4):
            n += 1
            if ok(O(m, t), m): bad.append(("Owin", m, t))
    print("O full odd window t<=7m+3, m<=60:", n, "blocks")
    for name, f, kk in (("L4", L4, 4), ("L6", L6, 6), ("L8", L8, 8)):
        cnt = 0
        for m in range(0, 1501):
            B = f(m); cnt += 1
            if len(B) != 2*m+kk or ok(B, m): bad.append((name, m, ok(B, m)))
        print(name, "m<=1500:", cnt, "blocks")
    cnt = 0
    for m in range(0, 401):
        cnt += 1
        if ok(F1(m), m) or len(F1(m)) != 2*m+1: bad.append(("F1", m))
    print("F1 m<=400:", cnt)
    cnt = 0
    for m in range(0, 31):
        for k in range(16*m+8, 16*m+8+2*40, 2):
            cnt += 1
            if ok(stacked(m, k), m) or len(stacked(m, k)) != k: bad.append(("stack", m, k))
    print("stacked even k in [16m+8, 16m+86], m<=30:", cnt)
    # fattening: lines at offset mu fattened by h; and offset-0 blocks found by search
    base0 = {1: [(3, 1, 2)]}
    for G in (2, 3, 4, 5):
        s = search(0, G, first=(G != 2))
        print("offset 0, G =", G, ":", "none" if not s else ("%d blocks (all)" % len(s) if G == 2 else s[0]))
        if s: base0[G] = s[0]
    cnt = 0
    for G, B in base0.items():
        for h in range(0, 25):
            F = fatten(B, 0, h); cnt += 1
            if ok(F, h) or len(F) != (2*h+1)*G: bad.append(("fat0", G, h))
    for name, f in (("L4", L4), ("L6", L6), ("L8", L8), ("F1", F1)):
        for mu in range(0, 8):
            for h in range(0, 8):
                F = fatten(f(mu), mu, h); cnt += 1
                if ok(F, (2*h+1)*mu+h): bad.append(("fat", name, mu, h))
    for mu in range(0, 5):
        for t in range(1, 6):
            for h in range(0, 6):
                F = fatten(O(mu, t), mu, h); cnt += 1
                if ok(F, (2*h+1)*mu+h): bad.append(("fatO", mu, t, h))
    print("fattened blocks checked:", cnt)
    print("TOTAL bad:", len(bad), bad[:10])
