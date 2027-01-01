"""Routes A, B (both starts), C of opening_v2.md rebuilt from the text, at the level of numbers.  Own code.
L = 64 and the true steps 30L, L/4, floor(3i/4); feeder sizes far below the proof's.  Checks items 1-5, 7 and that no number is used twice."""
import random, sys, bisect
def sites(rng,k,E,step):
    """feeder, other, feeder, other ...; each followed by 0 or 1 forced site; worst-case numbers: up to 5i-3 multiples excluded"""
    used=[];F=[]
    def put():
        i=len(used); t=0 if i==0 else rng.randint(0,5*i-3)
        s=set(used)
        while t in s: t+=1
        used.append(t); return t
    for r in range(max(k,E)):
        if r<k: F.append(put()); 
        if r<k and r and rng.random()<.9: put()
        if r<E: put(); 
        if r<E and rng.random()<.9: put()
    F.sort()
    for r,p in enumerate(F): assert p<=20*r
    return [p*step for p in F],sorted(u*step for u in used)
def routeB(seed,start,S,m,L=64):
    rng=random.Random(seed); step=30*L; X=start; Y=S-X; k=Y//m+1
    F,A=sites(rng,k,k,step); F=[f+X for f in F]; site=set(a+X for a in A)
    left={0,2} if start==1 else {0,1,3}
    bounds=[2+r*m for r in range(k)]
    p=lambda y:F[min(k-1,(y-2)//m)]
    vs=[1]; spare={}   # index -> spares left
    spare[0]=1; jump=[]; J=set(); inner=[]; paid=0; i=1; nextslot=2
    def newleft(a,why):
        assert a>=X and a not in left and a not in site,(why,a); left.add(a)
    def block(a,b):   # no multiple structure: nearest jump number closer than L?
        q=bisect.bisect_left(J_sorted,a-L+1); return q<len(J_sorted) and J_sorted[q]<a+L
    J_sorted=[]; end=None
    # events: switches at bounds, windows at L*i
    ev=sorted([(b,0,r) for r,b in enumerate(bounds) if r and b<Y]+[(L*q,1,q) for q in range(1,Y//L+1)])
    for y,kind,q in ev:
        if kind==0:
            for h in range(y+F[q-1],y+F[q]):
                if h>=S: break
                # adversarial-ish: random start among eligible, then scan
                hi=min(len(vs)-1,y//2//L); ok=False
                for c in (rng.randint(1,hi) for _ in range(400)):
                    if c%3==0 or spare[c]<1 or vs[c]>y//2: continue
                    a=h-vs[c]
                    if a in site or block(a,0): continue
                    newleft(a,'jump'); bisect.insort(J_sorted,a); spare[c]-=1; ok=True; break
                assert ok,'no centre for a jump'
        else:
            W=[v for v in range(L*q,L*q+L//4)]
            if W[-1]>=Y or any(v+p(v)>=S for v in W): break
            vj=vs[3*q//4]; good=[]
            for v in W:
                x=v+p(v)-vj
                if x in left or x in site: continue
                good.append(v)
            assert len(good)>=L//4-7,len(good)
            v=rng.choice(good); newleft(v+p(v)-vj,'x'); inner.append(v+p(v)-vj)
            assert spare[3*q//4]>=1; spare[3*q//4]-=1
            vs.append(v); spare[q]=2
    # places: slots y pay y+p(y), jumps fill between, so 0..S-1 each once
    pay=0
    first=3 if start==1 else 4
    assert 2+F[0]==first
    fillers=sum(1 for y in range(max(2,S-F[-1]-5),Y) if y+p(y)>=S); assert fillers<=F[-1]-X
    allin=sorted(a-X for a in (left|site) if a>=X)
    for r in (100,1000,10**4,10**5,S//10,S//2): 
        c=bisect.bisect_left(allin,r); assert c<=5*r/L+12+2*F[-1]*r/S*2+len(site),(r,c)
    O=[c for c in range(1,len(vs)) if c%3 and spare[c]>0 and vs[c]<S/5]; 
    low=1.0; bad=left|site
    for j in [0,1,2,S//10]+[rng.randint(0,S//10) for _ in range(20)]:
        low=min(low,sum((S+j-vs[c]) not in bad for c in O)/len(O))
    assert low>=.5
    if start==2: assert all(a%2==0 for a in site)
    print(f'B start {start}: S={S} feeders {k} jumps {len(J_sorted)} centres {len(vs)} Q/(S/10L)={len(O)/(S/(10*L)):.3f} worst share able to pay {low:.3f} OK')
def routeA(seed,S,m,L=64):
    rng=random.Random(seed); step=30*L; k=S//m+1; F,A=sites(rng,k,k,step); site=set(A); left=set(site); usedu=set(); n=0
    for q in range(1,k):
        y=q*m
        for h in range(y+F[q-1],min(S,y+F[q])):
            for _ in range(500):
                u=rng.randint(0,y//2)
                if u in usedu or h-u in left: continue
                usedu.add(u); left.add(h-u); n+=1; break
            else: raise SystemExit('A: no payer')
    O=[u for u in range(0,S//5) if u not in usedu]
    low=min(sum((S+j-u) not in left for u in O)/len(O) for j in [0,1,S//10]+[rng.randint(0,S//10) for _ in range(5)])
    assert len(O)>=S/10 and low>=.5
    print(f'A: S={S} feeders {k} jumps {n} Q={len(O)} able {low:.3f} OK')
def routeC(seed,t,Lam=8,worst=True):
    rng=random.Random(seed); B=64*Lam; ell=40*(4*B+2); ell+=ell%2; lam=ell//2; X=lam*t
    top=ell//40
    br=[sorted(rng.sample(range(top+1),B)) if not worst else list(range(top-B+1,top+1)) for _ in range(t)]
    pool=[(lam*i+b) for i in range(t) for b in br[i]]; free=set(pool)
    right=set(); tg=[]; x=y=0; paid=0; U=0; ulog=0
    def sep(h):
        nonlocal U
        assert U<=4*h/ell and h>=ell-1,(U,h)
        hi=bisect.bisect_right(pool,h/4)-1
        assert pool[0]<=h/4 and h/4<=x
        for tr in range(2000):
            u=pool[rng.randint(0,hi)] if tr<1900 else pool[tr-1900]
            if u not in free: continue
            r=h-u; q=bisect.bisect_left(tg,r-Lam+1)
            if r in right or (q<len(tg) and tg[q]<r+Lam): continue
            assert r>y; free.discard(u); right.add(r); bisect.insort(tg,r); U+=1; return
        raise SystemExit('C: no choice')
    while True:
        h=x+y; assert h==paid
        if y in right: sep(h); paid+=1; y+=1; continue
        right.add(y); paid+=1
        if x==X-1: break
        if (x+1)%lam==0: sep(h+1)
        paid+=1; x+=1; y+=1
    Y=y; S=X+Y; assert paid==S and all(r in right for r in range(Y+1))
    assert (ell-1)*t<=S<=1.1*ell*t
    O=[u for u in free if u<S/5]; low=min(sum((S+j-u) not in right for u in O)/len(O) for j in [0,S//10]+[rng.randint(0,S//10) for _ in range(10)])
    assert len(O)>=(19*Lam-4.4)*t and low>=.5
    print(f'C: ell={ell} t={t} S={S} separate {U} bound {4*S/ell:.0f} Q={len(O)} able {low:.3f} OK')
for s in range(2):
    routeB(s,1,6*10**7,2*10**7); routeB(s,2,6*10**7,2*10**7)
    routeA(s,2*10**7,2*10**6)
    routeC(s,40); routeC(s,60,4,False)
