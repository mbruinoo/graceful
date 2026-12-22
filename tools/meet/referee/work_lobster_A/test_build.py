import random,sys,itertools
from build import *
R=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 1)
from collections import Counter
C=Counter();mx=0
def rec(tag,ok,w=None):
    C[tag,bool(ok)]+=1
    if not ok and C[tag,False]<4:print('BAD',tag,w,flush=True)
S=lambda M,m:[s for r in range(m+1) for s in itertools.combinations_with_replacement(range(1,M+1),r)]
# 1 Theorem 2 exactly at the bound, all sizes, every order of arms; and with extras
for m,M in ((1,14),(2,6),(3,3)):
    P=list(itertools.product(range(1,M+1),repeat=m))
    for a in P:
        for b in P:
            g=reduce(gcd,a+b);k=(sum(b)//g-m,sum(a)//g-m)
            for e in ((0,0),(R.randrange(4),R.randrange(4))):
                K=(k[0]+e[0],k[1]+e[1]);w=[(K[0],a),(K[1],b)];rec('thm2 at bound' if e==(0,0) else 'thm2 plus',check(w,assemble([thm2(a,b,*K)])),w)
for _ in range(300):
    m=R.randint(1,6);g=R.choice([1,1,2,3,7]);a=tuple(g*R.choice([1,2,R.randint(1,40)]) for _ in range(m));b=tuple(g*R.randint(1,20) for _ in range(m))
    gg=reduce(gcd,a+b);K=(sum(b)//gg-m,sum(a)//gg-m);w=[(K[0],a),(K[1],b)];L=assemble([thm2(a,b,*K)]);mx=max(mx,len(L));rec('thm2 big',check(w,L),w)
# 2 Theorem 1 with the explicit lengths: at the least leaves this walk allows, one fewer refused, at the closed-form bound, and random above
def explicit_ring(a,b,d,three,K=None,rnd=R):
    g,z,B0,N=explicit(a,b,d);mv=loops(a,b,d,z,g,range(-1,-g-1,-1),rnd)
    if mv is None:return None
    L=least(a,b,d,z,mv,three)
    return z,mv,L,B0,N
for three,sets in ((False,[(a,b,()) for a in S(3,2)[1:] for b in S(3,2)[1:]]),(True,[(a,b,d) for a in S(2,1)[1:] for b in S(2,1) for d in S(2,1)[1:]]+[((2,2),(),(2,)),((1,1),(1,),(1,)),((2,4),(),(6,)),((4,),(6,),(2,)),((3,),(3,),(3,)),((1,),(1,1),(1,)),((1,),(),(1,1))])):
    for a,b,d in sets:
        r=explicit_ring(a,b,d,three);t='thm1 explicit '+('three' if three else 'two')
        rec(t+' walk',r,(a,b,d))
        if not r:continue
        z,mv,L,B0,N=r
        rec(t+' within closed form',L[0]<=B0 and L[1]<=(B0*(1+N) if three else B0) and (not three or L[2]<=B0),(a,b,d,L,B0,N))
        for e in (0,R.randrange(5)):
            K=[max(0,x+e*R.randrange(2)) for x in L[:3 if three else 2]]
            if sum(K)>60000:C[t+' skipped size',True]+=1;continue
            w=[(K[0],a),(K[1],b)]+([(K[2],d)] if three else []);ring=ring1(a,b,d,z,mv,K,three);l=assemble([ring]);mx=max(mx,len(l));rec(t,check(w,l),w)
# 3 end node
for m in range(0,7):
    for _ in range(300):
        a=tuple(R.choice([1,2,3,R.randint(1,30)]) for _ in range(m))
        K=max(0,5*m-4)+R.choice([0,0,1,5]) if m>=2 else R.randrange(4)
        w=[(K,a)];p=endpiece(K,a);rec(f'end m={m}',p and check(w,assemble([],p),throat=m<2),w)
# 4 whole lobsters by small walks
def small(a,b,d,three,cap=60):
    k=len(a)+len(b)+len(d);A=len(a);g=reduce(gcd,a+b+d)
    for hi in (4,8,14,25,60,200,1000):
        for _ in range(cap):
            z=[R.randint(1,hi) for _ in range(k)]
            c=[x//g for x in a]+[-x//g for x in b+d]
            r=-sum(c[i]*z[i] for i in range(1,k))
            if r<=0 or r%c[0]:continue
            z[0]=r//c[0]
            if b: st=[-x for x in range(1,min(z[A:A+len(b)])+1)]
            else: st=[-x for x in range(1,3*hi)]
            if len(st)<g:continue
            mv=loops(a,b,d,z,g,R.sample(st,g),R)
            if mv:return z,mv
    return None
def lobster(s,M,m,armless=0.2):
    rings=[];w=[]
    while len(w)<s:
        rest=s-len(w);t=R.random()
        A=lambda:tuple(R.randint(1,M) for _ in range(R.randint(1,m)))
        if rest==1 or t<armless:
            if rest==1 and R.random()<.7:break
            K=R.randrange(4);rings.append(single(K));w.append((K,()));continue
        three=rest>=3 and R.random()<.5
        a,b,d=A(),(A() if R.random()<.6 or not three else ()),(A() if three else ())
        r=small(a,b,d,three)
        if not r:
            C['no small walk',True]+=1;continue
        z,mv=r;L=least(a,b,d,z,mv,three);K=[max(0,x)+R.choice([0,0,1,3]) for x in L[:3 if three else 2]]
        rings.append(ring1(a,b,d,z,mv,K,three));w+=[(K[0],a),(K[1],b)]+([(K[2],d)] if three else [])
    last=None
    if len(w)<s:
        a=tuple(R.randint(1,M) for _ in range(R.randint(1,m)));K=R.randrange(3) if len(a)==1 else 5*len(a)-4+R.randrange(3);w.append((K,a));last=endpiece(K,a);assert last
    return rings,last,w
for i in range(1500):
    rings,last,w=lobster(R.choice([1,2,3,4,5,8,15,40]),R.choice([1,2,3,8]),R.choice([1,2,3]))
    l=assemble(rings,last);mx=max(mx,len(l));rec('whole, gap kept' if last is None or len(w[-1][1])<2 else 'whole, end node with 2+ arms',check(w,l,throat=last is None or len(w[-1][1])<2),w)
    if len(l)>4 and i%5==0:   # controls: must be caught
        w2=list(w);j=R.randrange(len(w));w2[j]=(w2[j][0]+1,w2[j][1]);rec('control caught',not check(w2,l,False));
        if w[j][0]>0 and len(w)>1:
            j2=(j+1)%len(w);w3=list(w);w3[j]=(w[j][0]-1,w[j][1]);w3[j2]=(w[j2][0]+1,w[j2][1]);rec('control caught',not check(w3,l,False))
for k in sorted(C):print(k[0],'OK' if k[1] else 'FAILED',C[k])
print('largest',mx)
