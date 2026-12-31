"""Referee C: exact exponents of distinct_B, written from the page. Everything in powers of n."""
from fractions import Fraction as F
def thm1(e_h,e_m,e_w,e_k,e_g,Delta=None):
    B=1-e_m; H=1-e_k if Delta is None else None
    r={'hub up edges':-e_h,'aside |S|':-e_h,'aside mg':e_m+e_g-1,'rho':e_h-B/2,'E':e_w-e_m,'1/w':-e_w,
       'sum q eta':e_h-B/2,'fourth root':F(3,4)*e_h-B/4}
    if Delta is None:
        r.update({'match j>=1':e_h-B/3,'match j=0':(e_k-e_m-B)/3,'Z_H/B':H-B,'H1':H-e_g,'H2':e_m+H+e_g-1,'H3':(e_m+H-1)/2,'H4':e_m+H-1})
    else: r['match']=(Delta-B)/3+F(2,3)*e_h
    return r
def thm2(c,h,m,w,k,gx,thin):
    "h,m,w,gx,thin in units of c; k absolute; value must be < bound (units of c)"
    N=1/c; H=N-k*N; B=N-m; g=H+gx; q=-thin; need=-(1+h+thin)
    return {'|S|/rho^2':(-h+2,-1),'mg':(m+g-N,-1),
     'fourth root':(-(B+3*q)/4,need),'match j>=1':(-(B+2*q-h)/3,need),'match j=0':((k*N-m-2*q-B)/3,need),
     'sqrt(L/qB)':(-(q+B)/2,need),'Z_H/B':(H-B,need),'mHg/n':(m+H+g-N,need),'sqrt(mH/n)':((m+H-N)/2,need),
     'mH/n':(m+H-N,need),'hw/m':(h+w-m,-1),'3rd of (4)':(F(3,2)*h+(m+thin-N)/2,-1),'4th of (4)':(2*h+m+thin-N,-1),
     '1/w':(-w,-1),'Z_H/g':(-gx,-1),'U thin':(h-thin,-3),'U tails':(-h,-3),'U parents in E':(w-m,-3),'U left-overs':(need,-3)}
def show(t,r):
    print('==',t)
    for a,v in r.items():
        if isinstance(v,tuple): print(f'{a:16s}{float(v[0]):10.4f}c  must be < {float(v[1]):8.4f}c  slack {float(v[1]-v[0]):8.4f}c', '' if v[0]<v[1] else '  <-- FAILS')
        else: print(f'{a:16s} n^({v})')
    if not isinstance(v,tuple): print('  largest:',max(r.values()))
show('Theorem 1',thm1(F(1,10),F(1,5),F(1,10),F(7,10),F(2,5)))
show('Theorem 1, few edges at a node',thm1(F(1,9),F(2,9),F(1,9),None,0,Delta=F(1,9)))
d=F(1,1000)
show('Theorem 2, c=1/130',thm2(F(1,130),F(7,2),F(19,2),F(19,4),F(61,100),F(3,2),7))
show('par. 7 as printed, m=5.025c',thm2(F(1,101),3025*d,5025*d,1025*d,F(293,505),1025*d,6050*d))
show('par. 7 with m=5.075c',thm2(F(1,101),3025*d,5075*d,1025*d,F(293,505),1025*d,6050*d))
# ---- the lead: one strip per hub and block. Round H loses m|H|^2 + sqrt(m|H|nL) + m|H|L in Theorem 1, nothing in Theorem 2.
r=thm1(F(1,9),F(2,9),F(1,9),F(2,3),0); H=F(1,3); del r['H1'],r['H2']; r['m|H|^2/n']=F(2,9)+2*H-1; show('LEAD Theorem 1, every tree, e=1/9',r)
def lead2(c,h,m,w,kN,thin):
    r=thm2(c,h,m,w,kN*c,0,thin); N=1/c
    for a in ('mg','mHg/n','sqrt(mH/n)','mH/n','Z_H/g'): del r[a]
    r['m|H|/k* (shift against surplus)']=(m+(N-kN)-kN,-1); r['m/k* (chance against surplus)']=(m-kN,-2); r['m/n']=(m-N,-1); return r
e=F(1,50); show('LEAD Theorem 2, c=1/91',lead2(F(1,91),3+e,5+3*e,1+e,F(486,10),6+2*e))
# Supremum by hand: h>3, thin>h+3, w>1, m>h+w+1; k*n-exponent K (units of c, N=1/c): m+N-2K<-1 and K < N-2*thin-3*(1+h+thin), so N > 90.
