"""Own simulation (from the text of the page) of route B with the repaired even start, and of route C.
B: left 3,0,1 / right 0,1 as q1..q5 (q1=L3,q2=R0,q3=L0,q4=R1,q5=L1), first feeder left 2, sites 2+step*k. X=2, Y=S-2."""
import random, bisect
def B(S,m,L,step,rng,even=True):
    H=2 if even else 1
    sizes=[];
    while sum(sizes)<S: sizes.append(int(m*rng.choice([1,1,1,1.5,3])))
    k=len(sizes); P=[H]; occ={H}
    for r in range(1,k): # worst allowed growth: r-th number up to 20(r-1) steps (sites inserted in between)
        P.append(H+step*max((P[-1]-H)//step+1, rng.randrange(10*r,20*r+1)))
    sites=set(P)|{H+step*rng.randrange(0,20*k) for _ in range(3*k)}
    left=set(sites)|({0,1,3} if even else {0,2}); right={0,1}
    paid=dict.fromkeys(range(4 if even else 3)); 
    def pay(h):
        assert h not in paid and h<S,h; paid[h]=None
    bounds=[2]
    for s in sizes: bounds.append(bounds[-1]+s)
    spare={}; v=[1]; gaps=[]; X=[]; r=0; fill=0; 
    y=2; nxt=None
    while y<=S-H-1:
        if r+1<k and y==bounds[r+1]:
            for h in range(y+P[r],min(y+P[r+1],S)):
                for i in spare:
                    u=v[i]; t=h-u
                    if 2*u<=y and t not in left and all(abs(t-q)>=L for q in gaps): break
                else: raise AssertionError('no centre')
                del spare[i]; left.add(t); gaps.append(t); assert 2*t>=y; pay(h)
            r+=1
        if y%L==0:
            i=y//L; j=3*i//4; c=[]
            for w in range(y,min(y+L//4,S-H)):
                pw=P[min(bisect.bisect_right(bounds,w)-1,k-1)]
                if w+pw-v[j] not in left: c.append(w)
            assert len(c)>=min(L//4,S-H-y)-7; nxt=(i,j,rng.choice(c)) if c else None
        if y+P[r]>=S: fill+=1
        else:
            pay(y+P[r])
            if nxt and nxt[2]==y:
                i,j,_=nxt; assert len(v)==i; v.append(y); x=y+P[r]-v[j]; assert x not in left; left.add(x); X.append(x)
                if i%3: spare[i]=1
        right.add(y); y+=1
    assert sorted(paid)==list(range(S)) and right==set(range(S-H)) and set(range(H))<=left
    inner=sorted(t for t in left if t>=H); off=sum(v[i]<S/5 for i in spare)
    for j in (0,S//20,S//10): assert sum(v[i]<S/5 and S+j-v[i] not in left for i in spare)>=off/2
    print('B even' if even else 'B page','S',S,'feeders',k,'largest p/S %.4f'%(P[-1]/S),'gaps',len(gaps),'fillers',fill,'offers*L/S %.3f'%(off*L/S),
          'inner*L/r worst %.2f'%max((c+1)*L/(t-H+1) for c,t in enumerate(inner) if t>20*L))
def C(t,l,Lam,rng):
    lam=l//2; br=[j*lam+o for j in range(t) for o in sorted(rng.sample(range(l//40),64*Lam))]
    used=set(); sep=[]; x=y=h=0; right=set(); worst=0
    def separate(h):
        nonlocal worst
        assert h>=l-1
        for u in br:
            assert 4*u<=h,'no branch node'
            if u in used: continue
            q=h-u
            if q in right or any(abs(q-s)<Lam for s in sep): continue
            used.add(u); assert q>y; sep.append(q); right.add(q); break
        worst=max(worst,(len(sep)-1)*l/h)
    while True:
        assert h==x+y
        if y in right: separate(h); h+=1; y+=1; continue
        right.add(y); h+=1
        if x==lam*t-1: break
        if (x+1)%lam==0: separate(h)
        h+=1; x+=1; y+=1
    S=lam*t+y; assert h==S and set(range(y+1))<=right and (l-1)*t<=S<=1.1*l*t and worst<=4
    off=[u for u in br if u<S/5 and u not in used]
    for j in (0,S//20,S//10): assert sum(S+j-u not in right for u in off)>=len(off)/2
    print('C S',S,'paths',t,'separate',len(sep),'max U(h)*l/h %.2f'%worst,'offers',len(off),'of',64*Lam*t)
for s in range(4):
    rng=random.Random(s)
    B(1000000,200000,64,16,rng,True); B(1000000,200000,64,16,rng,False); C(20,40*64*2*2,2,rng)
