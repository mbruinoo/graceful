# most used lemma: joining rule + rounding, at the first theorem's own sizes; heights 1..5; and the control that must fail
from engine import *; import sys
random.seed(int(sys.argv[1])); MODE['mid']=True; MODE['shapes3']=False
tot=0;least=10**99;wr=0;worst=0
def tree(h,lev,H,l,W,n=None):
    if h==0: return E(random.randint(int(l),int(1.5*l)) if n is None else n)
    w=int(W/8**(H-0-lev-0) ) if False else int(W/Q(8)**(h_low(h)))
    a=tree(h-1,lev+1,H,l,W); 
    b=tree(random.choice([h-1,random.randint(0,h-1)]),lev+1,H,l,W)
    x,y=sorted((a,b),key=lambda t:t.n)
    if y.n>Q(29,10)*x.n:
        b=tree(h-1,lev+1,H,l,W)
    return J(w,a,b)
def h_low(h): return h-1   # parents shrink by 8 per level going up
for it in range(int(sys.argv[2])):
    H=random.randint(1,5); e=random.choice([1,5]); wmin=2**H*(320*e+1200); W=wmin*8**(H-1); l=100*8**H*W
    T=tree(H,0,H,l,W)
    ok=True
    def chk(N):
        if isinstance(N,J):
            a,b=N.kids; assert max(a.n,b.n)<=Q(29,10)*min(a.n,b.n); chk(a);chk(b)
    try: chk(T)
    except AssertionError: continue
    mu=Q(wmin,20); setm(T,mu)
    P=pos(T,Q(0)); beta=T.n-size(P); assert beta<=8**(H+1)*W-3*W; worst=max(worst,float(beta/(8**(H+1)*W)))
    for _ in range(12):
        a,b=random.choice(P); z=random.choice([a,b,a+(b-a)*Q(random.randint(0,999),1000)])
        L=build(T,z); r=verify(L,mu,z,T.n); assert r is None,r
        K=len(L.o); assert K<4*2**H
        q,bad=real(L,e); assert not bad; least=min(least,q); tot+=1
        x=random.choice(L.e)                         # control: shift the ownership of two boundaries
        y=random.choice(L.e)
        if x is not y and L.l[x['bd']]>0 and L.l[y['bd']]>0:
            x['bd'],y['bd']=y['bd'],x['bd']; wr+=verify(L,mu,z,T.n) is None
print('built',tot,'least free place/depth',least,'beta/bound max',worst,'controls accepted (want 0)',wr)
