#!/usr/bin/env python3
"""The table of kernels of notes/zero_anywhere.md, checked row by row.
Labelling turned over: p on 0, v on N.  A shape lists the children of v and the non-leaf children of p, e.g.
  v(c(z) l) p(e(f)).  A row gives every number as a formula in N and free numbers.
Check: for many N of the class there are free numbers for which all numbers are whole, different, in
[N/400, N), and the numbers are exactly the lengths.   python3 rows.py"""
import re, random
from fractions import Fraction as Q
ROWS = [
# class, site, unit, shape, formulas (in order; free numbers first as 'y')
# ---- N odd, the smaller tree has only v with an odd number of children
('odd','F1 u=v','leaf+leg','v(c l a(b))','a=y; c=(N-y)/2; b=(N+y)/2; l=N-y'),
('odd','F1 u=v','3 legs','v(c a1(b1) a2(b2) a3(b3))','a1=y; a2=N-y; b2=a2/2; a3=x; c=N-x; b1=X(a1,a3); b3=X(a3,a1)'),
('odd','F1 u=v','tail 1','v(c t(a(b)))','t=y; a=y/2; b=y/4; c=N-y'),
('odd','F1 u=v','tail 2','v(c t(a(b) d(e)))','t=y; c=N-y; a=x; d=y-x; b=x/2; e=(y-x)/2'),
('odd','F1 u=c','leaf+leg','v(c(l a(b)))','a=y; c=(N-y)/2; b=(N+y)/2; l=c-y'),
('odd','F1 u=c','3 legs','v(c(a1(b1) a2(b2) a3(b3)))','a1=y; c=(N-y)/2; b1=(N+y)/2; a2=c-y; a3=c/2; b2=X(a2,a3); b3=X(a3,a2)'),
('odd','F1 u=c','tail 1','v(c(t(a(b))))','c=y; t=2*y; a=N-y; b=N-3*y'),
('odd','F1 u=c','tail 2','v(c(t(a(b) d(e))))','a=y; c=(N-y)/2; b=(N+y)/2; t=c/2; d=t-y; e=d/2'),
('odd','F1 u free','leaf+leg','v(c) p(u(l a(b)))','u=x; a=y; l=x-y; c=(N-y)/2; b=(N+y)/2'),
('odd','F1 u free','3 legs','v(c) p(u(a1(b1) a2(b2) a3(b3)))','u=x; a1=y; c=(N-y)/2; b1=(N+y)/2; a2=x-y; a3=x/2; b2=X(a2,a3); b3=X(a3,a2)'),
('odd','F1 u free','tail 1','v(c) p(u(t(a(b))))','a=y; u=4*y; t=2*y; c=(N-y)/2; b=(N+y)/2'),
('odd','F1 u free','tail 2','v(c) p(u(t(a(b) d(e))))','a=y; t=x; u=2*x; d=x-y; e=d/2; c=(N-y)/2; b=(N+y)/2'),
('odd','F1 at p','leg','v(c) p(e(f))','e=y; c=(N-y)/2; f=(N+y)/2'),
('odd','F1 at p','tail 1','v(c) p(e(f(g)))','f=y; e=2*y; c=(N-y)/2; g=(N+y)/2'),
('odd','F1 at p','tail 2','v(c) p(e(f(g) h(i)))','f=y; e=x; h=x-y; i=h/2; c=(N-y)/2; g=(N+y)/2'),
# ---- N odd, the smaller tree is D(1,b): v(c(z))
('odd','D1 v','2 leaves','v(c(z) l k)','c=y; l=(N-y)/2; z=(N+y)/2; k=N-y'),
('odd','D1 v','leaf+leg','v(c(z) a(b) l)','l=y; c=(2*N-y)/3; z=(N+y)/3; a=N-y; b=(N-2*y)/3'),
('odd','D1 v','3 legs','v(c1(z1) c2(z2) c3(z3) c4(z4))','c1=y; c2=N-y; c3=x; c4=N-x; z2=c2/2; z4=c4/2; z1=X(c1,c3); z3=X(c3,c1)'),
('odd','D1 v','tail 1','v(c(z) t(a(b)))','t=y; c=N-y; a=y/2; z=X(c,a); b=X(a,c)'),
('odd','D1 v','tail 2','v(c(z) t(a(b) d(e)))','d=x; c=N-2*x; z=2*x; t=N-x; a=4*x-N; b=5*x-2*N; e=x/2'),
('odd','D1 c','leaf+leg','v(c(z l a(b)))','c=x; a=N-x; b=N-2*x; z=y; l=x-y'),
('odd','D1 c','3 legs','v(c(z a1(b1) a2(b2) a3(b3)))','a1=y; c=(N-y)/2; b1=(N+y)/2; z=c-y; a2=x; a3=c-x; b2=x/2; b3=a3/2'),
('odd','D1 c','tail 1','v(c(z t(a(b))))','t=2*y; a=y; c=(N-y)/2; b=(N+y)/2; z=c-t'),
('odd','D1 c','tail 2','v(c(z t(a(b) d(e))))','a=y; t=x; d=x-y; e=d/2; c=(N-y)/2; b=(N+y)/2; z=c-x'),
('odd','D1 z','2 leaves','v(c(z(l k)))','c=x; z=N-x; l=N-2*x; k=z/2'),
('odd','D1 z','leaf+leg','v(c(z(l a(b))))','c=x; z=N-x; l=N-2*x; a=z/2; b=z/4'),
('odd','D1 z','3 legs','v(c(z(a1(b1) a2(b2) a3(b3))))','c=x; z=N-x; a1=N-2*x; a2=y; a3=z-y; b3=a3/2; b1=X(a1,a2); b2=X(a2,a1)'),
('odd','D1 z','tail 1','v(c(z(t(a(b)))))','b=y; c=N-2*y; z=N-y; t=2*y; a=3*y-N'),
('odd','D1 z','tail 2','v(c(z(t(a(b) d(e)))))','c=y; z=N-y; t=(N-y)/2; a=N-3*y; b=N-2*y; d=(5*y-N)/2; e=d/2'),
('odd','D1 p','leg','v(c(z)) p(e(f))','e=N-2*y; c=y; f=N-y; z=y/2'),
('odd','D1 p','tail 1','v(c(z)) p(e(f(g)))','f=y; e=2*y; c=(N-y)/2; g=(N+y)/2; z=c/2'),
('odd','D1 p','tail 2','v(c(z)) p(e(f(g) h(i)))','f=y; e=x; h=x-y; i=h/2; c=(N-y)/2; g=(N+y)/2; z=c/2'),
('odd','D1 pile leaf','2 leaves','v(c(z)) p(e(f h))','c=y; e=(N-3*y)/2; f=N-y; h=(N+y)/2; z=2*y'),
('odd','D1 pile leaf','leaf+leg','v(c(z)) p(e(l f(g)))','f=y; e=x; l=x-y; c=(N-y)/2; g=(N+y)/2; z=c/2'),
('odd','D1 pile leaf','3 legs','v(c(z)) p(u(a1(b1) a2(b2) a3(b3)))','u=x; a1=y; c=(N-y)/2; z=c/2; b1=(N+y)/2; a2=x-y; a3=x/2; b2=X(a2,a3); b3=X(a3,a2)'),
('odd','D1 pile leaf','tail 1','v(c(z)) p(u(t(a(b))))','a=y; u=4*y; t=2*y; c=(N-y)/2; z=c/2; b=(N+y)/2'),
('odd','D1 pile leaf','tail 2','v(c(z)) p(u(t(a(b) d(e))))','a=y; t=x; u=2*x; d=x-y; e=d/2; c=(N-y)/2; z=c/2; b=(N+y)/2'),
# ---- N odd, the smaller tree is v with two legs
('odd','2L v','2 leaves','v(c1(z1) c2(z2) l k)','c1=y; l=N-y; c2=x; k=N-x; z1=y/2; z2=x/2'),
('odd','2L v','leaf+leg','v(c1(z1) c2(z2) c3(z3) l)','c1=y; l=N-y; c2=x; c3=N-x; z3=c3/2; z1=X(c1,c2); z2=X(c2,c1)'),
('odd','2L v','3 legs','v(c1(z1) c2(z2) c3(z3) c4(z4) c5(z5))','c1=y; c2=N-y; c3=x; c4=N-x; z2=X(c2,c4); z4=X(c4,c2); c5=(N-y)/2; z1=(N+y)/2; z3=X(c3,c5); z5=X(c5,c3)'),
('odd','2L v','tail 1','v(c1(z1) c2(z2) t(a(b)))','c1=y; c2=N-y; t=(N-y)/2; z1=(N+y)/2; a=X(t,c2); z2=X(c2,t); b=a/2'),
('odd','2L v','tail 2','v(c1(z1) c2(z2) t(a(b) d(e)))','c1=y; c2=N-y; t=(N-y)/2; z1=(N+y)/2; a=x; d=t-x; z2=X(c2,a); b=X(a,c2); e=d/2'),
('odd','2L c','2 leaves','v(c1(z k l) c2(w))','w=y; c1=N-2*y; z=2*y; k=N-3*y; l=2*N-4*y; c2=4*y-N'),
('odd','2L c','leaf+leg','v(c1(z l a(b)) c2(w))','c1=y; c2=N-y; a=x; l=y-x; z=y/2; w=X(c2,a); b=X(a,c2)'),
('odd','2L c','3 legs','v(c1(z a1(b1) a2(b2) a3(b3)) c2(w))','c1=y; c2=N-y; w=c2/2; a1=x; z=y-x; a2=q; a3=y-q; b3=a3/2; b1=X(a1,a2); b2=X(a2,a1)'),
('odd','2L c','tail 1','v(c1(z t(a(b))) c2(w))','c1=y; c2=N-y; w=c2/2; t=x; z=y-x; a=x/2; b=x/4'),
('odd','2L c','tail 2','v(c1(z t(a(b) d(e))) c2(w))','c1=y; c2=N-y; w=c2/2; t=x; z=y-x; a=q; d=x-q; b=q/2; e=d/2'),
('odd','2L z','2 leaves','v(c1(z(l k)) c2(w))','c2=y; c1=2*y; z=N-2*y; l=N-4*y; k=N-y; w=y/2'),
('odd','2L z','leaf+leg','v(c1(z(l a(b))) c2(w))','c1=y; c2=N-y; w=c2/2; a=x; z=(y-x)/2; b=(y+x)/2; l=z-x'),
('odd','2L z','3 legs','v(c1(z(a1(b1) a2(b2) a3(b3))) c2(w))','c1=y; c2=N-y; w=c2/2; a1=x; z=(y-x)/2; b1=(y+x)/2; a2=z-x; a3=z/2; b2=X(a2,a3); b3=X(a3,a2)'),
('odd','2L z','tail 1','v(c1(z(t(a(b)))) c2(w))','a=y; c1=8*y; z=4*y; t=2*y; c2=N-8*y; w=X(c2,a); b=X(a,c2)'),
('odd','2L z','tail 2','v(c1(z(t(a(b) d(e)))) c2(w))','t=y; z=2*y; c1=4*y; c2=N-4*y; a=x; d=y-x; e=d/2; w=X(c2,a); b=X(a,c2)'),
('odd','2L p','leg','v(c1(z1) c2(z2)) p(e(f))','e=x; c1=y; c2=N-y; z2=c2/2; z1=X(c1,e); f=X(e,c1)'),
('odd','2L p','tail 1','v(c1(z1) c2(z2)) p(e(f(g)))','e=x; c1=y; c2=N-y; z2=c2/2; z1=X(c1,e); f=X(e,c1); g=f/2'),
('odd','2L p','tail 2','v(c1(z1) c2(z2)) p(e(f(g) h(i)))','e=x; f=q; h=x-q; i=h/2; c1=y; c2=N-y; z2=c2/2; z1=X(c1,f); g=X(f,c1)'),
('odd','2L pile leaf','2 leaves','v(c1(z1) c2(z2)) p(e(f h))','f=y; h=x; c1=N-y; c2=N-x; e=x+y-N; z1=c1/2; z2=c2/2'),
('odd','2L pile leaf','leaf+leg','v(c1(z1) c2(z2)) p(e(l f(g)))','e=x; f=q; l=x-q; c1=y; c2=N-y; z2=c2/2; z1=X(c1,f); g=X(f,c1)'),
('odd','2L pile leaf','3 legs','v(c1(z1) c2(z2)) p(u(a1(b1) a2(b2) a3(b3)))','u=x; a1=q; a2=x-q; a3=x/2; c1=y; c2=N-y; z2=c2/2; z1=X(c1,a1); b1=X(a1,c1); b2=X(a2,a3); b3=X(a3,a2)'),
('odd','2L pile leaf','tail 1','v(c1(z1) c2(z2)) p(u(t(a(b))))','a=q; t=2*q; u=4*q; c1=y; c2=N-y; z2=c2/2; z1=X(c1,a); b=X(a,c1)'),
('odd','2L pile leaf','tail 2','v(c1(z1) c2(z2)) p(u(t(a(b) d(e))))','a=q; t=x; u=2*x; d=x-q; e=d/2; c1=y; c2=N-y; z2=c2/2; z1=X(c1,a); b=X(a,c1)'),
# ---- N = 2 mod 4, the smaller tree is D(1,b)
('two','D1 v','2 leaves','v(c(z) l k)','c=y; l=N-y; k=N/2; z=y/2'),
('two','D1 v','leaf+leg','v(c(z) a(b) l)','l=N/2; c=y; a=N-y; z=y/2; b=a/2'),
('two','D1 v','3 legs','v(c1(z1) c2(z2) c3(z3) c4(z4))','c1=y; c2=N-y; c3=x; c4=N-x; z1=y/2; z2=c2/2; z3=x/2; z4=c4/2'),
('two','D1 v','tail 1','v(c(z) t(a(b)))','t=y; a=y/2; b=y/4; c=N-y; z=c/2'),
('two','D1 v','tail 2','v(c(z) t(a(b) d(e)))','t=y; c=N-y; z=c/2; a=x; d=y-x; b=x/2; e=d/2'),
('two','D1 c','leaf+leg','v(c(z l a(b)))','c=x; a=N-x; b=N-2*x; z=y; l=x-y'),
('two','D1 c','3 legs','v(c(z a1(b1) a2(b2) a3(b3)))','c=x; a1=N-x; b1=N-2*x; a2=y; a3=x-y; b2=y/2; b3=a3/2; z=x/2'),
('two','D1 c','tail 1','v(c(z t(a(b))))','c=x; t=N-x; a=N-2*x; b=a/2; z=x/2'),
('two','D1 c','tail 2','v(c(z t(a(b) d(e))))','c=x; t=N-x; a=N-2*x; b=a/2; d=t/2; e=t/4; z=x/2'),
('two','D1 z','2 leaves','v(c(z(l k)))','c=x; z=N-x; l=N-2*x; k=z/2'),
('two','D1 z','leaf+leg','v(c(z(l a(b))))','c=x; z=N-x; l=N-2*x; a=z/2; b=z/4'),
('two','D1 z','3 legs','v(c(z(a1(b1) a2(b2) a3(b3))))','c=x; z=N-x; a1=N-2*x; b1=a1/2; a2=y; a3=z-y; b2=y/2; b3=a3/2'),
('two','D1 z','tail 1','v(c(z(t(a(b)))))','c=x; z=N-x; t=N-2*x; a=t/2; b=t/4'),
('two','D1 z','tail 2','v(c(z(t(a(b) d(e)))))','c=x; z=N-x; t=N-2*x; a=y; d=t-y; b=y/2; e=d/2'),
('two','D1 p','leg','v(c(z)) p(e(f))','e=N-2*y; c=y; f=N-y; z=y/2'),
('two','D1 p','tail 1','v(c(z)) p(e(f(g)))','e=N-2*y; c=y; f=N-y; z=y/2; g=f/2'),
('two','D1 p','tail 2','v(c(z)) p(e(f(g) h(i)))','c=y; e=(N-3*y)/2; f=N-y; h=(N+y)/2; z=2*y; g=f/2; i=h/2'),
('two','D1 pile leaf','2 leaves','v(c(z)) p(e(f h))','c=y; e=(N-3*y)/2; f=N-y; h=(N+y)/2; z=2*y'),
('two','D1 pile leaf','leaf+leg','v(c(z)) p(e(l f(g)))','c=y; e=(N-3*y)/2; f=N-y; l=(N+y)/2; z=2*y; g=f/2'),
('two','D1 pile leaf','3 legs','v(c(z)) p(u(a1(b1) a2(b2) a3(b3)))','c=y; z=y/2; u=N-2*y; a1=N-y; b1=a1/2; a2=x; a3=u-x; b2=x/2; b3=a3/2'),
('two','D1 pile leaf','tail 1','v(c(z)) p(u(t(a(b))))','c=y; z=y/2; u=N-2*y; t=N-y; a=t/2; b=t/4'),
('two','D1 pile leaf','tail 2','v(c(z)) p(u(t(a(b) d(e))))','c=y; z=y/2; u=N-2*y; t=N-y; a=x; d=t-x; b=x/2; e=d/2'),
]

def parse(s):
    par, st, last = {}, [], None
    for t in re.findall(r'[a-z]\w*|\(|\)', s):
        if t == '(': st.append(last)
        elif t == ')': st.pop()
        else:
            if st: par[t] = st[-1]
            last = t
    return par
def place(par, form, N, rnd, tries=60000, low=400):
    """numbers for the kernel: node -> number, or None.  X(a,b): the crossing of two nodes a, b that each have one
    child left: the child of the smaller one gets half the sum, the child of the larger one half the difference."""
    F = [tuple(t.strip() for t in z.split('=', 1)) for z in form.split(';')]
    F = [(a, compile(b, '', 'eval')) for a, b in F]
    for _ in range(tries):
        env = {'N': Q(N), 'X': lambda a, b: (a+b)/2 if a < b else (a-b)/2}
        for q in 'xyq': env[q] = Q(rnd.randrange(N//low+1, N if rnd.random() < .5 else N//4))
        val = {}
        for a, c in F:
            t = eval(c, env)
            if t.denominator != 1 or not N//low <= t < N: break
            val[a] = env[a] = t
        else:
            if len(set(val.values())) < len(val): continue
            val = {a: int(t) for a, t in val.items()}
            L = sorted(abs((N if w == 'v' else 0 if w == 'p' else val[w]) - val[u]) for u, w in par.items())
            assert L == sorted(val.values()), (form, N, val, L)
            return val
    return None
if __name__ == '__main__':
    rnd = random.Random(5); bad = 0
    for cls, site, unit, shape, form in ROWS:
        par = parse(shape); par.pop('v', None); par.pop('p', None)
        res = range(1, 48, 2) if cls == "odd" else range(2, 48, 4)
        fail = [r for r in res if place(par, form, 48*4004+r, rnd) is None]
        names = {z.split('=')[0].strip() for z in form.split(';')}
        if fail or names != set(par): bad += 1; print('PROBLEM', cls, site, unit, shape, fail, names ^ set(par))
    print(len(ROWS), 'rows,', bad, 'with a problem; every class of N mod 48 checked')
