# Referee A, LONG_ARMS_10 sections 1-2: own builder. At EVERY junction of trees with the conditions at their limits, build
# an actual rough labelling (checked by six.verify: page three's conditions, margins, open gap) at every breakpoint of the
# claim [w+c(S), |N|-d(S)] and at random places.  Free root anywhere at least m inside the root block (page ten's change).
from fractions import Fraction as Q
from functools import lru_cache
import random
import six
class N:
    def __init__(s,size,X=None,Y=None,w=0): s.size=Q(size);s.X=X;s.Y=Y;s.w=Q(w);s.leaf=X is None
    def tup(s): return ('e',s.size) if s.leaf else ('j',s.w,s.X.tup(),s.Y.tup())
def small(n): return min(n.X,n.Y,key=lambda t:t.size)
def cd(n,m):     # the claim's c and d for branch n held at margin m
    if n.leaf: return m,m
    c,d=cd(small(n),m+n.w); return n.w+c,d
@lru_cache(None)
def build(n,t,m):
    if not 0<=t<=n.size: return None
    if n.leaf:
        L=six.endstretch(n.size,t); return L if L and six.margins_ok(L,m) else None
    w=n.w
    for P,F in ((n.X,n.Y),(n.Y,n.X)):
        for above in (True,False):
            tp=t-w if above else t-F.size-w
            x=P.size-tp+w if above else F.size-tp
            if not 0<=tp<=P.size: continue
            Fl=free(F,x,m+w)
            if Fl is None: continue
            Pl=build(P,tp,m+w)
            if Pl is None: continue
            L=six.join(Pl,Fl,w,above)
            if L and six.margins_ok(L,m): return L
    return None
def free(F,x,m):
    if F.leaf:
        if not m<=x<=F.size-m: return None
        A=six.mk(F.size,{0:(x,True),1:(Q(0),False)}); return ([A],[],A,0)
    w=F.w; c,d=cd(F,m)
    lo,hi=max(x+m,c),min(x+w-m,F.size-d)        # t' with x at least m inside [t'-w, t']
    if lo>hi or w<2*m: return None
    for tp in ((lo+hi)/2,lo,hi):
        L=build(F,tp,m)
        if L:
            b,e,r,re=six.deep(L); r[1][re]=(x-(tp-w),True); return (b,e,r,re)
    return None
def make(h,T,W,depth,rng,mode):
    """branch of height <= h with total T; parent stretch at depth d is W/4^(H-1-d)"""
    if h==0: return N(T)
    w=W/4**(H-1-depth) if mode!='eqw' else W
    R=T-w; end=(h==1) or rng.random()<.3
    hs=0 if end else h-1
    kind=rng.choice(('low','high','high','mid'))
    if mode=='equal': S=R/2
    elif mode=='near': S=(R-2*W)/2
    elif mode=='wide': S=R/(1+Q(5,2))
    else:
        top=(S_end_hi:=None)
        sl=(R-6*W)/2                                    # B = S + 6W
        sh=(R+6*W)/Q(5,2) if hs==0 else (R+10*W)/3      # B = 1.5S - 6W  or  B = 2S - 10W
        S={'low':sl,'high':sh,'mid':(sl+sh)/2}[kind]
    B=R-S
    if S<100*W or B<100*W: return None
    hb=h-1
    if hs==0: X=N(S)
    else:
        X=make(hs,S,W,depth+1,rng,mode)
    Y=make(hb,B,W,depth+1,rng,mode) if (B>=260*W*2**(hb-1) if hb>0 else True) else N(B)
    if X is None: X=None
    if X is None or Y is None: return None
    return N(T,X,Y,w)
def junctions(n,m,W,out):
    if n.leaf: return
    out.append((n,m)); junctions(n.X,m+n.w,W,out); junctions(n.Y,m+n.w,W,out)
def check_conditions(n,W,H,strict):
    if n.leaf: assert n.size>=100*W; return
    S,B=sorted((n.X,n.Y),key=lambda t:t.size)
    assert n.w<=W
    for c in (n.X,n.Y):
        if not c.leaf: assert c.w>=4*n.w
        check_conditions(c,W,H,strict)
    if strict:
        assert B.size-S.size>=6*W and B.size<=2*S.size-10*W
        if S.leaf: assert B.size<=Q(3,2)*S.size-6*W
def points(n,m,W,rng):
    S,B=sorted((n.X,n.Y),key=lambda t:t.size); w=n.w; A=3*W
    c,d=cd(S,m+w); lo,hi=w+c,n.size-d
    base=[lo,hi,S.size+w-A,B.size+w-A,B.size+w,B.size+w+A,S.size+w,n.size/2]
    if S.leaf:
        for off in (w,B.size+w):
            for k in (-1,-Q(1,2),0,Q(1,2),1): base.append(off+S.size/2+k*(m+w))
    pts={p+e for p in base for e in (0,Q(1,7),-Q(1,7))}
    pts|={lo+(hi-lo)*Q(rng.randrange(10**6),10**6) for _ in range(12)}
    return [p for p in pts if lo<=p<=hi]
def run(mode,h,trees,seed):
    global H
    H=h; rng=random.Random(seed); W=Q(4**8*20000); done=0; tested=0; miss=0; missing_trees=0
    while done<trees:
        n=make(h,W*rng.randrange(330,500)*2**h if h>1 else W*rng.randrange(330,700),W,0,rng,mode)
        if n is None: continue
        check_conditions(n,W,h,mode=='ok'); build.cache_clear()
        mu=(W/4**(h-1) if mode!='eqw' else W)/20
        J=[];junctions(n,mu,W,J); bad=0
        for j,m in J:
            for z in points(j,m,W,rng):
                L=build(j,z,m); tested+=1
                if L is None: bad+=1
                else: six.verify(L,j.tup(),z,m)
        miss+=bad; missing_trees+=bad>0; done+=1
    return tested,miss,missing_trees
if __name__=='__main__':
    for h,t in ((1,150),(2,80),(3,40),(4,20),(5,8),(6,4)):
        a,b,c=run('ok',h,t,h); print('limits, height %d: %d trees, %d places asked, %d not built'%(h,t,a,b),flush=True)
    for mode in ('equal','near','wide'):
        for h in (1,3):
            a,b,c=run(mode,h,20,9); print('CONTROL %s, height %d: %d of %d not built, %d of 20 trees'%(mode,h,b,a,c),flush=True)
