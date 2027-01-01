#!/usr/bin/env python3
"""The slope certificate for the three boundary shapes (Part P section 2.2), recomputed by us.
g(t)=min(1,(m/t)^(6/7)), c_e=a_v+a_w, A=sum 1/c_e, V(x)=sum g(x/c_e)/c_e / A,
J(x)=sum g(x/(2a_v))/(2a_v) / A.  Between breakpoints both are affine in x^(-6/7), so the
largest J/V is at a breakpoint or in the two ends; all are evaluated (floating point)."""
def g(t): return 1.0 if t <= 1 else t**(-6/7)
def star():
    return [10.0]*16 + [1.0], [(0, 16)]*0 + [(i, 16) for i in range(16)]
def spider(arms, slope, short=None):
    a, e = [1.0], []
    for k, n in enumerate(arms):
        prev = 0
        for i in range(1, n + 1):
            a.append(short if (short and n == 1) else slope(i)); e.append((prev, len(a) - 1)); prev = len(a) - 1
    return a, e
shapes = {'16-star': (star(), .002125),
          '20,20,20': (spider([20]*3, lambda i: (28/(28 - i))**12), .002415),
          '160,160,1': (spider([160, 160, 1], lambda i: (200/(200 - i))**18, 4.5), .000037)}
for name, ((a, e), claim) in shapes.items():
    ce = [a[i] + a[j] for i, j in e]; A = sum(1/c for c in ce)
    V = lambda y: sum(g(y/c)/c for c in ce)/A
    J = lambda y: sum(g(y/(2*v))/(2*v) for v in a)/A
    pts = sorted(set(ce + [2*v for v in a]))
    ratios = [J(y)/V(y) for y in pts + [pts[0]/10, pts[-1]*10]]
    print('%-10s margin %.6f (claimed >= %.6f) J(0)=%.6f A=%.4f max c_e=%.3g max 2a=%.3g %s' % (
        name, 1 - max(ratios), claim, J(0), A, max(ce), 2*max(a),
        'holds' if 1 - max(ratios) >= claim and J(0) < .99562 and A > 1 and max(ce) < 1e13 else 'FAILS'))
