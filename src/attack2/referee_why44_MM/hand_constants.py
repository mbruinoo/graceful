#!/usr/bin/env python3 -B
"""Item 5: recompute the hand constants of Section 2.4 from the equations in the text."""
from fractions import Fraction as Fr
import itertools
# (ii) shadow bound 5D+2 for D<=11
print('5D+2 for D=11:',5*11+2,'(K=57)')
# derivation: below: (m-lo-hi)+(hi-lo)+2(lo-g)+delta <= 3 + D + 2(2D-2) + 3 ; above: 2(g-hi)+(hi-lo)+(lo+hi-m)+delta <= 2(2D-2)+D+4+2
for D in range(1,12):
    below=3+D+2*(2*D-2)+3; above=2*(2*D-2)+D+4+2
    assert below==5*D+2 and above==5*D+2
print('both bounds equal 5D+2 for D=1..11')
K=57
# Claim K: list every lower bound on m used, as exact strict inequalities  m > f(K)
conds={
 'sigma(a)>K  [m-2K-1>K]':3*K+1,
 'b>hi in case sigma(a)=b  [m-2K-1>(m+15)/2]':4*K+17,
 'sigma(b)>K in case sigma(a)=b [m-4K-4>K]':5*K+4,
 'b+e>m in case sigma(a)=b [2(m-2K-1)... = 2m-6K-5>m]':6*K+5,
 'c<lo in case sigma(a)=b [4K+4<(m-14)/2]':8*K+22,
 'sigma(b)>K in case sigma(a)=e [m-4K-2>K]':5*K+2,
 'c<lo in case sigma(a)=e [2K+1<(m-14)/2]':4*K+16,
 'case b<=K: sigma(a)>K [m-4K-4>K]':5*K+4,
}
for k,v in conds.items(): print('  need m >',v,' :',k)
mneed=max(conds.values())+1
print('smallest m satisfying all (strict):',mneed,'   document: 8K+23 =',8*K+23)
# brute check that for m=479 all the explicit inequalities hold and for m=478 the c<lo one fails (by the bound used in the text)
def ok(m):
    lo_min=Fr(m-14,2)
    return (m-2*K-1>K and Fr(m-2*K-1)>Fr(m+15,2) and m-4*K-4>K and 2*m-6*K-5>m and 4*K+4<lo_min and m-4*K-2>K and 2*K+1<lo_min)
print('all inequalities hold at m=479:',ok(479),' at m=478:',ok(478),' at m=480:',ok(480))
# sanity: lo,hi bounds from (c): lo+hi-m in [-3,4], hi-lo=D<=11
assert all( (m-3-D)/2 >= (m-14)/2 and (m+4+D)/2 <= (m+15)/2 for m in (479,) for D in range(0,12))
print('lo>=(m-3-D)/2>=(m-14)/2 and hi<=(m+4+D)/2<=(m+15)/2 for D<=11: OK; lo at m=479 >=',-(-(479-14)//2))
# (v)-(vii): D=5-s, s in {1,2,3}
print('D=5-s:',{s:5-s for s in (1,2,3)})
# D=2 alpha/beta: sigma(c) <= 12
mx1=max(6-eps+d for eps in range(-3,5) for d in range(-1,4)); mx2=max(6+eps+d for eps in range(-3,5) for d in range(-2,3))
print('alpha/beta: max sigma(c) below',mx1,'above',mx2,'(text: <=12)')
# gamma table: recompute c-b symbolically as c-b = A*m + Be*eps + Bb*db + Bc*dc via solving the shadow equations with Fractions
def solve(side,assign,m,eps,db,dc):
    a=Fr(m+eps,2)
    if side=='below': # sigma(h)=m-2h+d  -> h=(m-sigma+d)/2
        if assign=='ab':   # sigma(b)=a, sigma(c)=b
            b=(m-a+db)/2; c=(m-b+dc)/2
        else:              # sigma(b)=b, sigma(c)=a
            b=Fr(m+db,3); c=(m-a+dc)/2
    else:              # sigma(h)=2h-m+d -> h=(m+sigma-d)/2
        if assign=='ab':
            b=(m+a-db)/2; c=(m+b-dc)/2
        else:
            b=Fr(m-db); c=(m+a-dc)/2
    return a,b,c
doc={('below','ab'):(Fr(1,8),Fr(3,8),Fr(-3,4),Fr(1,2),66),('below','ba'):(Fr(-1,12),Fr(-1,4),Fr(-1,3),Fr(1,2),78),
     ('above','ab'):(Fr(1,8),Fr(-1,8),Fr(1,4),Fr(-1,2),40),('above','ba'):(Fr(-1,4),Fr(1,4),Fr(1),Fr(-1,2),28)}
for (side,assign),(A,Be,Bb,Bc,mbound) in doc.items():
    # check formula c-b = A m + Be eps + Bb db + Bc dc on many points
    for m in (100,101,479,1000):
        for eps in range(-3,5):
            for db in range(-2,4):
                for dc in range(-2,4):
                    a,b,c=solve(side,assign,m,eps,db,dc)
                    assert c-b==A*m+Be*eps+Bb*db+Bc*dc,(side,assign)
    # actual maximum m over parameter ranges with |c-b|=3 (real solution of the linear equation)
    rng_b=range(-1,4) if side=='below' else range(-2,3)
    best=None
    for eps in range(-3,5):
        for db in rng_b:
            for dc in rng_b:
                for tgt in (3,-3):
                    # A m = tgt - Be eps - Bb db - Bc dc
                    mm=(tgt-Be*eps-Bb*db-Bc*dc)/A
                    best=mm if best is None or mm>best else best
    print('gamma row',side,assign,': formula for c-b verified; max real m with |c-b|=3 is',float(best),'; text bound',mbound,'OK' if best<=mbound else 'TEXT BOUND TOO SMALL')
