"""python3 trees.py own K SECONDS SEED  (random shapes, w = 3^K)  or  python3 trees.py w729 "[(leg,leg,leg)]" : whole trees by build.py, checked by final.cpp.  Expected before running: 'right' or a stop for
lack of room; no 'wrong tree', no failed assertion."""
import sys,random,time,collections
from build import build,Stop,colour
from final import final
SP=lambda *l:[(0,i+1,x) for i,x in enumerate(l)]
def shape(L,r):
    """random tree without nodes of degree 2 with L leaves"""
    E=[(0,1),(0,2),(0,3)];n=4;lv=3
    while lv<L:
        if r.random()<.5: v=r.choice([v for v in range(n) if sum(v in e for e in E)>2]);E.append((v,n));n+=1
        else:
            i=r.randrange(len(E));u,v=E.pop(i);E+=[(u,n),(n,v),(n,n+1)];n+=2
        lv+=1
    return E
def small_s(S,k,seed,H,want):
    """shorten the longest stretch by an even number, so that only `want` rows of type 5.3 are needed"""
    s=build(S,k,seed,H=H,ask_s=True);u,v,l=S[H];return S[:H]+[(u,v,l-2*(s-want))]+S[H+1:] if s>want else S
seen=collections.Counter()
def note(d):
    for p in d['parts']:
        for x in p:seen[x]+=1
    for i,t,p,x in d['stretches']:seen['stretch of part %d, p = %s'%(t,p if p<3 else '3 or more')]+=1
    seen['R/50 or nearer to the borders 3/4, 1/4, 5/4']+=sum(min(abs(x-y) for y in(.25,.75,1.25))<.02 for *_,x in d['stretches'])
def one(S,k,seed,show=True,**a):
    t=time.time()
    try: r=build(S,k,seed,**a)
    except Stop as e: print('stop      ',[l for *_,l in S],e,flush=True);return 'stop'
    f=final(*r[:3],S)
    if f=='right':note(r[3])
    print('%-10s'%f,[(u,v,l) for u,v,l in S] if show else '',r[3],'%ds'%(time.time()-t),flush=True);return f
if __name__=='__main__':
    c=collections.Counter();what=sys.argv[1];r=random.Random(5);t0=time.time()
    if what=='own':
        k=int(sys.argv[2]);lim=float(sys.argv[3]);r=random.Random(int(sys.argv[4]));w=3**k;base={3:3000,4:9000,5:20000}[k]
        while time.time()-t0<lim:
            L=r.choice((3,4,5,6,7) if k>3 else (3,4));E=shape(L,r);m=len(E);R=base*r.uniform(3.5,4.5);H=r.randrange(m);S=[]
            for i,(u,v) in enumerate(E):
                x=r.choice((r.uniform(.4,.75),.75,r.uniform(.75,1.25),1.249,1.25,r.uniform(1.25,2.3),2.249,2.251));x=min(x,.5*w/m/2-1.5) if k>3 else r.uniform(.4,1.2)
                S.append((u,v,int(2*R*x)+r.randrange(2)))
            rest=int(R*w)-sum(l for i,(*_,l) in enumerate(S) if i!=H);S[H]=S[H][:2]+(rest+r.randrange(2),)
            if S[H][2]<max(l for *_,l in S):continue
            sd=r.randrange(10**6)
            if k>3:S=small_s(S,k,sd,H,r.randrange(12))
            c[one(S,k,sd)]+=1
    if what=='w729':
        # s = 0 or 1 by choice of the longest leg (the page's own w for three stretches: 40*9 = 360 <= 729)
        for legs in eval(sys.argv[2]):H=max(range(3),key=lambda i:legs[i]);c[one(small_s(SP(*legs),6,1,H,1),6,1)]+=1
    print(dict(c))
    print('what occurred in the right ones:',dict(sorted(seen.items())))
