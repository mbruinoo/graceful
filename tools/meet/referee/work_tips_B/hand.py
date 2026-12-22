# hand.py : sections 1 and 2.  (1) nest for t = 0, 1, every K <= 1500, and the failure count for t >= 2; (2) added path; (3) which nest tips come off
# (closed form g = s - 2g only) ; (4) pair swap for every legal set of d up to s; (5) mixes a legs of 2, b legs of 3, rebuilt by my own formulas.
from core import *
from itertools import combinations
import sys
bad = 0
for K in range(1, 1501):
    for t in (0, 1): bad += not okfill(nest(K, t), t)
for t in range(2, 12):
    for K in range(t, 80): bad += sum(x > 2*K for x, y in nest(K, t)) != t//2
print('nest: wrong', bad); bad = 0
for t in range(0, 60):
    p = [0]+zig(t); bad += sorted(p[1:]) != list(range(t+1, 3*t+2)) or sorted(abs(a-b) for a, b in zip(p, p[1:])) != list(range(1, 2*t+2)) or any((a < 2*t+1) == (b < 2*t+1) for a, b in zip(p, p[1:])) or p[-1]-(2*t+1) != t
print('added path: wrong', bad); bad = 0
def good_tips(legs):                     # tips of the filling that obey the bracket rule among the new arcs (old arcs all lie above, all longer)
    A = [(min(a, b), max(a, b)) for l in legs for a, b in zip((0,)+tuple(l), l)]; r = []
    for l in legs:
        y = l[-1]; p = (0,)+tuple(l); d = abs(p[-1]-p[-2]); me = (min(p[-1], p[-2]), max(p[-1], p[-2]))
        if all((a < y < b) == (b-a > d) for a, b in A if (a, b) != me): r.append(tuple(l))
    return r
for t in (0, 1):
    for K in range(1, 200):
        S = 2*K+2*t+1; g = good_tips(nest(K, t)); bad += g != ([(2*S//3, S//3)] if S % 3 == 0 else [])
print('nest tips, exactly one iff 3 | s: wrong', bad); bad = 0
def swap(legs, S, D):
    m = {abs(x-y): (x, y) for x, y in legs}; out = []
    for d in D:
        for k in (S-2*d, d, 3*d): del m[k]          # KeyError if two d touch the same pair
        out += [(S-d, d, (S+d)//2), ((S+3*d)//2, (S-3*d)//2, (S-d)//2)]
    return list(m.values())+out
c = 0
for t in (0, 1):
    for K in range(1, 110):
        S = 2*K+2*t+1; D = [d for d in range(t+1, S) if d % 2 and (d-S) % 4 == 0 and 5*d < S]
        for r in range(len(D)+1):
            for T in (combinations(D, r) if len(D) <= 6 else [D[:r], D[len(D)-r:]]): c += 1; bad += not okfill(swap(nest(K, t), S, T), t)
print('pair swaps', c, 'wrong', bad); bad = 0
def mix(a, b, t):                        # the repair text of tips_B.md, section 2
    M = 2*a+3*b
    if b % 2 == 0:
        S = M+2*t+1; base = nest(M//2, t); low = t+1; ex = []
    elif t == 0:
        S = M
        if S < 5: return None
        base = [l for l in nest((M-1)//2, 0) if abs(l[0]-l[1]) != S-4]; ex = [(S, S-2, 2)]; low = 3
    else:
        S = M+2; h = S//2
        if S < 25: return None
        cutl = {S-4, S-6, S-8} | ({1, 3, 5} if h % 2 == 0 else {1, 3, 7})
        base = [l for l in nest((M-1)//2, 1) if abs(l[0]-l[1]) not in cutl]; low = 9
        ex = [(2, S-1), (3, S-3), (S-4, 4)]+([(h, h-1), (h+2, h-2, h+3), (S-2, h+1)] if h % 2 == 0 else [(h-1, h), (h+1, h-3, h+4), (S-2, h+2)])
    D = [d for d in range(low, S) if d % 2 and (d-S) % 4 == 0 and 5*d < S][:b//2]
    return None if len(D) < b//2 else swap(base, S, D)+ex
def right(l, a, b, t): return l is not None and okfill(l, t) and sum(len(x) == 2 for x in l) == a and sum(len(x) == 3 for x in l) == b
c = 0
for t in (0, 1):
    for b in range(0, 61):
        lo = (7*b+1)//2+22
        for a in list(range(lo, lo+30))+[lo+301, 1000]: 
            if 2*a >= 7*b+44: c += 1; bad += not right(mix(a, b, t), a, b, t)
print('mixes at a >= 7b/2+22:', c, 'wrong', bad)
for t in (0, 1): print('t', t, 'rule works for every a from (b=1..8):', [1+max([a for a in range(1, 300) if not right(mix(a, b, t), a, b, t)], default=0) for b in range(1, 9)])
