"""Small checks for the fresh reading of vanishing_B.md (no code shared with check_vanishing_B)."""
from fractions import Fraction as Fr
import random, math
random.seed(1)
# 1. 5.2: C3 from recursion (5.2); number of good blocks with the page's constants.
def Hmax(g,T,zs):
    # upper bound of H(z), straight from the recursion
    from functools import lru_cache
    def H(z):
        if z<g-1: return 0.0
        return 2*z/g+2+(H(z/1.19) if z<=T/2 else H(z-0.05*T))
    return max(H(z)*g/z for z in zs)
g=10**6+1;T=10.0**12
C3=Hmax(g,T,[g*1.01**i for i in range(int(math.log(1.11*T/g)/math.log(1.01)))])
print("C3 from (5.2):",round(C3,1))
def ranges(z,T):      # x-ranges (list of intervals) for rows 2-6, less the zone (0.04T,0.05T]
    if z<=.04*T: I=(0,z/8)
    elif z<=.06*T: I=(z-.04*T,.4*z)
    elif z<T/2: I=(0,min(z/8,z-.05*T))
    elif z<.9*T: I=(max(0,z-.54*T),z/2-.03*T)
    else: I=(max(0,z-.95*T),z-.82*T)
    a,b=I
    if z<=.06*T: return [I]
    return [J for J in ((a,min(b,.04*T)),(max(a,.05*T),b)) if J[1]>J[0]]
C0=32;C2=240*C0;worst=9e9;room=9e9
for i in range(200001):
    z=C2*g*(1.1*T/(C2*g))**(i/200000)
    R=ranges(z,T); room=min(room,sum(b-a for a,b in R)/z)
    n=sum(max(0,math.floor((b-a-4*g)/(C0*g))-1) for a,b in R)
    worst=min(worst,n/(z/(40*C0*g)))
    assert max(b for a,b in R)<z/2-0.02*z          # already placed
print("least room/z: 1/%.1f ; blocks/(z/40C0g) >= %.2f"%(1/room,worst))
# 2. 3.2(c): tau1,tau2 solve (3.2), in exact numbers
for _ in range(200):
    d,e,V,Vz,r=[Fr(random.randint(1,99),random.randint(1,99)) for _ in range(5)]
    t1=-(d+(r+2)*e)/((r+1)*V); t2=4*(e+t1*V)/Vz
    assert 4*e+4*t1*V==t2*Vz and 2*d+2*r*e+2*(r-1)*t1*V==-t2*Vz
print("(3.2): ok")
# 3. Coincidences slot value = number value in (S3), (S4): share of parameters must fall like 1/N
def S3(row,u,v,p,q,N):
    s=lambda b,x: b+x if b<=N/2 else b-x
    if row==1: return [u,v,p+q],[p,s(v,q)]
    if row==2: return [u,q],[v,p]
    if row==3: return [u,q],[p,s(q,v)]
    if row==4: return [p,s(q,v)],[q,s(p,u)]
def near(x,N): return range(3*N//8,N//2+1) if x<=N/2 else range(N//2,5*N//8+1)
for N in (400,800):
    w={}
    for row in (1,2,3,4):
        for _ in range(150):
            u=random.randrange(1,N//2,2) if row==4 else random.randrange(1,N,2)
            v=random.randrange(1,N//2 if row in(3,4) else N,2)
            if row==2 and u==v: continue
            if row==4 and u==v: continue
            mid=range(3*N//8,5*N//8+1)
            P=[p for p in (mid if row==4 else near(u,N)) if p%2]
            Q=[q for q in (range(1,N//8+1) if row==1 else near(v,N) if row==2 else mid) if q%2]
            bad=0
            for p in P:
                for q in Q:
                    A,Y=S3(row,u,v,p,q,N); bad+=bool(set(A)&set(Y))
            w[row]=max(w.get(row,0),bad/len(P)/len(Q))
    print("S3 N=%d worst share with slot=number, times N:"%N,{k:round(x*N,1) for k,x in w.items()})
for N in (400,800):
    w={};wt=0
    for kind in "lsn":
        for _ in range(60):
            k=8;par=random.randint(0,1)
            L=random.sample([x for x in range(1 if kind=="l" else 0,(N//2 if kind=="l" else N)+1) if x%2==par],k)
            M=range(3*N//8,5*N//8+1);Z=range(1,N//8+1);bad=tot=0;pa=random.randint(0,1)
            for i in (M if kind!="s" else M):
                if i%2!=pa: continue
                for j in (M if kind=="l" else Z):
                    if (i+j+par)%2: continue
                    tot+=1;A=set();Y=set();b=False
                    for v in L:
                        a,y,z=(i,j,v) if kind=="l" else (v,i,j) if kind=="s" else (i,v,j)
                        a1=(a+y-z)//2;y2=(a+y+z)//2
                        assert N//8-1<=a1<=13*N/16 and y2<=7*N/8+1
                        A|={a,a1};Y|={y,y2}; b|= a1==a or y2==y or a1==y
                        if random.random()<.002 and a1!=y and a1!=a and y2!=y:
                            T=range(1,N//8+1) if not(kind=="n" and y<N/2) else range(-(N//8),0)
                            c=0
                            for t in T:
                                y1=a1-t;a2=y-t
                                assert 0<=y1<=N and 0<=a2<=N and abs(a-y1)<=N/2 and abs(a2-y2)==abs(a-y1) and abs(a2-y)==abs(a1-y1)
                                c+=bool({a,a1,a2}&{y1}) or a2 in (y,y2) or a==y1
                            wt=max(wt,c)
                    bad+=b or bool(A&Y)
            w[kind]=max(w.get(kind,0),bad/tot)
    print("S4 N=%d worst share, times N:"%N,{k:round(x*N) for k,x in w.items()},"; values t lost <=",wt)
# 4. ranges of 11.3 (units u, v), on a grid of exact tenths
F=lambda a,b:max(Fr(0),b-a)
core=(Fr(-8,10),Fr(58,10))
m1=min(F(max(core[0],Fr(v,10)-7),min(core[1],Fr(v,10)-Fr(41,10))) for v in range(51,101))
m3=min(F(max(core[0]-5,Fr(v,10)-7),min(core[1]-5,Fr(v,10)-Fr(41,10))) for v in range(0,52))
m2=9
for i in range(-100,450):
    u=Fr(i,100)
    lo,hi=(u+Fr(3,10),u+Fr(8,10)) if u>=0 else (-u+Fr(2,10),-u+Fr(7,10))
    for k in range(6):
        x=lo+(hi-lo)*k/5;v=u+x
        assert core[0]<=x<=core[1] and 0<=v<10
        a=max(u+Fr(1,2),v/2-Fr(9,10),core[0],v-core[1]);b=min(v/2+Fr(9,10),core[1],v-core[0])
        m2=min(m2,b-a)
print("11.3 least lengths (i),(iii),(Q2):",float(m1),float(m3),float(m2))
# 5. (S4), list of slots: MEAN share over lists (the worst in 3 depends on the luck of the lists)
for N in (400,800,1600):
    s=0;R=40
    for _ in range(R):
        L=[2*x for x in random.sample(range(N//2+1),8)];bad=tot=0
        for y in range(3*N//8,5*N//8+1,2):
            for z in range(2-y%2,N//8+1,2):
                if (y+z)%2: continue
                tot+=1
                A=set(L)|{(a+y-z)//2 for a in L};Y={y}|{(a+y+z)//2 for a in L}
                bad+=bool(A&Y)
        s+=bad/tot
    print("S4 slots, N=%d mean share times N: %.0f"%(N,s/R*N))
