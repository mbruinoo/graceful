"""Sections 2 and 7: finite facts about ranges, exact in fractions, for several eps.  number = s(1/2+eps*u), place = s(1+eps*v), kappa=10 eps, omega=eps/20, h<=omega.
Expected: every line 'ok'."""
from fractions import Fraction as Q
def ok(name,b): print('  %-78s %s'%(name,'ok' if b else 'FAILS')); assert b
for e in(Q(1,100),Q(1,1000),Q(1,10000)):
  for h in(Q(0),e/20):
    print('eps=%s h=%s'%(e,h));K=10*e;om=e/20;al=Q(1,2)-e-h;be=(1+K)*(Q(1,2)+e+h);lo,hi=al+4*om,be-4*om;N=lambda u:Q(1,2)+e*Q(u)
    U=lambda t:(t-Q(1,2))/e
    core=lambda x,y:lo<=x<=hi and lo<=y<=hi and 1<=x+y<1+K and abs(x-y)<=2*(e-2*om)*(x+y)
    # stages overlap in twos
    ok('a number is in at most two stretched intervals',(1+K)**2*al>be)
    ok('overlap zones: 4 omega bumps of q(t) and q(t/(1+kappa)) are disjoint',(1+K)*al>be/(1+K))
    # outer zones
    ok('low outer zone: partners u in [1.2,4] are core numbers and due places',lo<=N('1.2') and N(4)<=hi and al+N('1.2')>=1 and al+4*om+N(4)<1+K)
    ok('high outer zone: partners u in [-0.7,3]',lo<=N('-0.7') and be-4*om+N('-0.7')>=1 and be+N(3)<1+K)
    # every point of the core lies in an axis-parallel square of side omega/2 inside the core (grid of points, corners of the squares)
    def sq(x,y,test,w):
        return any(all(test(x+a+i*w,y+b+j*w) for i in(0,1) for j in(0,1)) for a in(0,-w) for b in(0,-w))
    g=[lo+(hi-lo)*Q(i,136) for i in range(137)];w=om/2
    pts=[(x,y) for x in g for y in g if core(x,y)]
    ok('core R: each grid point in a square inside R (%d points)'%len(pts),all(sq(x,y,core,w) for x,y in pts))
    q=2*(e-2*om);ln=lambda x,top,zt:min(top,zt-x,x*(1+q)/(1-q))-max(lo,1-x,x*(1-q)/(1+q))
    ok('core R: each core number has partners of length >= 0.05 eps',all(ln(x,hi,1+K)>=e/20 for x in g))
    sp=1+K
    band=lambda x,y:abs(x-y)<=2*(e-2*om)*min(x+y,sp)
    block=lambda x,y:lo<=x<=N('8.5') and lo<=y<=N('8.5') and 1<=x+y<=1+16*e and band(x,y)
    gb=[lo+(N('8.5')-lo)*Q(i,186) for i in range(187)];pb=[(x,y) for x in gb for y in gb if block(x,y)]
    ok('block core of the last stage: squares (%d points)'%len(pb),all(sq(x,y,block,w) for x,y in pb))
    ok('block core: each number has partners of length >= 0.05 eps',all(ln(x,N('8.5'),1+16*e)>=e/20 for x in gb))
    # repairs.  core of the stage before, in units of this one
    plo,phi=lo/(1+K),hi/(1+K)
    def meet(a,b,c,d): return min(b,d)-max(a,c)
    V=[Q(i,10) for i in range(0,101)]
    ok('left-over place, v<=5.1: parents of the stage before',all(meet(1+e*v-N(7),1+e*v-N('4.1'),plo,phi)>=e for v in V if v<=Q('5.1')))
    ok('left-over place, v>=5.1: parents of this stage',all(meet(1+e*v-N(7),1+e*v-N('4.1'),lo,hi)>=e for v in V if v>=Q('5.1')))
    ok('numbers u>=4.1 belong with positive chance to a later stage',N('4.1')>=(1+K)*al)
    ok('used for the next stage: y range is above everything this stage uses there',(1+K)*N('4.1')>N(7) and (1+K)*N(7)<Q(6,5))
    ok('left-over number u>=4.5: x in [5.6,5.8] core, place not due',N('5.8')<=hi+e*Q(1,10) and N('4.5')+N('5.6')>1+K)
    good=True
    for i in range(0,111):
        up=Q(-105,100)+Q(i,20)
        if up>Q('4.5'): break
        a,b=(up+Q('0.3'),up+Q('0.8')) if up>=0 else (-up+Q('0.2'),-up+Q('0.7'))
        for ux in(a,(a+b)/2,b):
            z=N(up)+N(ux);f=[N(up+Q(k,20)) for k in range(10,60)]
            n=[y2 for y2 in f if core(z-y2,y2)]
            good&=lo<=N(ux)<=hi and 1<=z<1+K and len(n)>=5
    ok('switch: for u<4.5 a core x and y2 >= y+eps/2 over a length >= 0.2 eps',good)
