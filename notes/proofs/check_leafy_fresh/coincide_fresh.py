"""Fresh reader: 8.7 by brute force. For random given elements, count parameter pairs for which all new elements are in range
and no slot equals a number; an identity would make the count 0. Also (S4) values t. n*=N0+1."""
import random
random.seed(5)
def mid(N,v): return 3*N<=8*v<=5*N
def nearmid(N,v,x): return mid(N,v) and ((2*v<=N) if 2*x<=N else (2*v>=N))
def run(N,trials):
    H=N//2; least={}
    L=lambda d:1<=d<=H
    R=lambda v:0<=v<=N
    def rec(k,c): least[k]=min(least.get(k,9),c/N**2)
    odd=lambda lo,hi:random.randrange(lo|1,hi+1,2)
    for _ in range(trials):
      for kind in ("ss","sn","sl","ll"):
        if kind=="ss": u,u2=odd(0,N),odd(0,N); u2=random.choice((u,u2,min(N-1,u+2)|1))
        if kind=="sn":
            u=odd(0,N);u2=odd(0,N)
            if u==u2: continue
        if kind=="sl": u,u2=odd(0,N),odd(1,H)
        if kind=="ll":
            u,u2=odd(1,H),odd(1,H)
            if u==u2: continue
        c=0
        for p in range(1,N+1,2):
          for q in range(1,N+1,2):
            if kind=="ss":
                if not(nearmid(N,p,u) and 8*q<=N): continue
                e=p+q;f=abs(u-p);g=u2+q if 2*u2<=N else u2-q
                sl={u,u2,e};nu={p,g};le=[q,f]
            elif kind=="sn":
                if not(nearmid(N,p,u) and nearmid(N,q,u2)): continue
                e=abs(p-q);f=abs(u-p);g=abs(u2-q); sl={u,q};nu={u2,p};le=[e,f,g]
            elif kind=="sl":
                if not(nearmid(N,p,u) and mid(N,q)): continue
                e=abs(p-q);f=abs(u-p);g=q+u2 if 2*q<=N else q-u2; sl={u,q};nu={p,g};le=[e,f,u2]
            else:
                if not(mid(N,p) and mid(N,q)): continue
                e=abs(p-q);f=p+u if 2*p<=N else p-u; g=q+u2 if 2*q<=N else q-u2; sl={p,g};nu={q,f};le=[e,u,u2]
            if sl&nu or not all(map(R,sl|nu)) or not all(map(L,le)) or len(set(le))<len(le): continue
            c+=1
        rec("S3"+kind,c)
      for kind in ("len","slot","num"):
        k=5; par=random.randrange(2)
        pool=[v for v in range(1 if kind=="len" else 0,(H if kind=="len" else N)+1) if v%2==par]
        V=random.sample(pool,k)
        if random.random()<.5: s0=random.randrange(len(pool)-k); V=pool[s0:s0+k]
        c=0; tmin=1
        for A in range(0,N+1,1):
          for B in range(0,N+1,1):
            r=[]
            if kind=="len":
                if not(mid(N,A) and mid(N,B)) or (A+B+par)%2: continue
                T=[(A,B,z) for z in V]
            elif kind=="slot":
                if not(mid(N,A) and 1<=B and 8*B<=N) or (A+B+par)%2 : continue
                T=[(a,A,B) for a in V]
            else:
                if not(mid(N,A) and 1<=B and 8*B<=N) or (A+B+par)%2 : continue
                T=[(A,y,B) for y in V]
            sl=set();nu=set();good=True
            for a,y,z in T:
                a1=(a+y-z)//2;y2=(a+y+z)//2
                if a1==a or y2==y or not R(a1) or not R(y2) or not L(z): good=False;break
                sl|={a,a1};nu|={y,y2}
            if not good or sl&nu: continue
            c+=1
            if random.random()<.02:
              for a,y,z in T:
                a1=(a+y-z)//2;y2=(a+y+z)//2;g=a-a1; cnt=0
                sg=-1 if (kind=="num" and 2*y<N) else 1
                for t0 in range(1,N//8+1):
                    t=sg*t0; y1=a1-t;a2=y-t
                    if not(R(y1) and R(a2) and L(abs(t)) and L(abs(g+t))) or abs(t)==abs(g+t): continue
                    if {a,a1,a2}&{y,y1,y2}: continue
                    assert abs(a1-y1)==abs(t)==abs(a2-y) and abs(a2-y2)==abs(g+t)==abs(a-y1) and abs(a1-y2)==z
                    cnt+=1
                tmin=min(tmin,cnt/N)
        rec("S4pairs "+kind,c); least["S4t "+kind]=min(least.get("S4t "+kind,1),tmin)
    return least
for N,tr in ((160,10),(320,8),(480,5)): print(N,{k:round(v,4) for k,v in run(N,tr).items()})
