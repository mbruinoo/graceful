"""Referee A: (i) roles in Lemma 2 step 1, with several leaves per number; (ii) number of candidate triples in (F-c);
(iii) S3, S4 ranges of Theorem 2, exhaustively for the worst elements; (iv) Lemma 1 solved after deleting a reserve."""
import random, itertools, collections
import numpy as np
R=random.Random(5)
# (i) every (g,t), g=(leaf a,y,z), t; all five edges in H (=all triples present); representatives for a1,a2
worst=0
for n in (16,24,32):
    leaves=[(v,j) for v in range(n) for j in range(R.choice((0,1,1,2,3)))]; R.shuffle(leaves); leaves=leaves[:n]
    rep={}
    for L in leaves: rep.setdefault(L[0],L)
    Y=set(range(n));D=set(range(1,n));c=collections.Counter()
    for L in leaves:
        a=L[0]
        for y in Y:
            for z in D:
                if (a+y+z)%2: continue
                a1=(a+y-z)//2;y2=(a+y+z)//2
                if a1 not in rep or y2 not in Y: continue
                for t in range(-n,n+1):
                    y1=a1-t;a2=y-t
                    if t and y1 in Y and a2 in rep and (z-y+a)//2+t:
                        A1,A2=rep[a1],rep[a2]
                        for role,e in enumerate(((L,y1),(A2,y),(A1,y2),(A1,y1),(A2,y2))): c[role,e]+=1
    m=[max((v for (r,_),v in c.items() if r==k),default=0)/n**2 for k in range(5)]
    print("roles, n =",n,"leaves",len(leaves),"max (g,t) per edge and role / n^2:",["%.2f"%x for x in m],"claimed 2")
# (ii) max number of (p,q,e) with links in F1, over kinds of u,u'
def cand(n,F,u,u2):
    # part 0 slots,1 numbers,2 lengths
    def third(p,v,q,w):
        if {p,q}=={0,1}: r=[abs(v-w)] if v!=w else []; return 2,r
        k=1-(p if p<2 else q); x,l=(v,w) if p<2 else (w,v)
        return k,[s for s in(x-l,x+l) if 0<=s<n]
    out=[]
    for (pu,u0) in (u,u2):
        P=set()
        for q in range(3):
            if q==pu: continue
            for f in F[q]:
                k,r=third(pu,u0,q,f); P|={(k,s) for s in r if s%2}
        out.append(P)
    T=set(); deg=collections.Counter()
    for (k,p) in out[0]:
        for (k2,q) in out[1]:
            if k==k2: continue
            j,r=third(k,p,k2,q)
            for e in r:
                tr=frozenset(((k,p),(k2,q),(j,e)))
                if tr not in T:
                    T.add(tr)
                    for x in tr: deg[x]+=1
    return len(T),max(deg.values())
n=100001;h=60;c=n//2
F=[set(2*x for x in R.sample(range(c//2-4000,c//2+4000),h)) for _ in range(2)]+[set(2*x for x in R.sample(range(1,3000),h))]
F0=[set(2*x for x in R.sample(range(c//2-4000,c//2+4000),h)) for _ in range(2)]+[set(2*x for x in R.sample(range(1,3000),h))]
for u,u2 in (((0,c+1),(0,c+31)),((0,c+1),(1,c+31)),((0,c+1),(2,3001)),((2,3001),(2,4001))):
    u=(u[0],u[1]|1);u2=(u2[0],u2[1]|1); N_,d=cand(n,F0,u,u2)
    print("(F-c) kinds",u[0],u2[0],": candidates / h^2 = %.2f (claimed 8), largest number on one element / h = %.2f (claimed 8)"%(N_/h**2,d/h))
# (iii) shares, full sets (density 1): S3 for all pairs of odd elements, S4 for random/extreme lists
def s3(N,u,u2):
    H=N//2;ok=lambda k,v: (0<=v<=N) if k<2 else 1<=v<=H
    def links(k,v):  # list of (kind p, p, kind f, f)
        o=[]
        if k<2:
            for p in range(1,N+1,2):
                f=abs(v-p)
                if ok(2,f): o.append(((1-k,p),(2,f)))
            for l in range(1,H+1,2):
                for f in (v-l,v+l):
                    if ok(1-k,f): o.append(((2,l),(1-k,f)))
        else:
            for kk in (0,1):
                for p in range(1,N+1,2):
                    for f in (p-v,p+v):
                        if ok(1-kk,f): o.append(((kk,p),(1-kk,f)))
        return o
    T=set()
    for (p,f) in links(*u):
        for (q,f2) in links(*u2):
            if p[0]==q[0] or f==f2: continue
            if {p[0],q[0]}=={0,1}: es=[(2,abs(p[1]-q[1]))]
            else:
                x,l=(p,q) if q[0]==2 else (q,p); es=[(1-x[0],x[1]-l[1]),(1-x[0],x[1]+l[1])]
            for e in es:
                if ok(*e) and e not in(f,f2): T.add(frozenset((p,q,e)))
    return len(T)
N=40;el=[(k,v) for k in(0,1) for v in range(1,N+1,2)]+[(2,l) for l in range(1,N//2+1,2)]
r=min((s3(N,u,v)/N**2,u,v) for u,v in itertools.combinations(el,2)); print("S3 full sets N=40: least triples/N^2, at",r)
def s4(N,p,lst,par):  # the two exclusions a1=a, y2=y (O(n) pairs per list element) are left out here: the list is the whole part
    H=N//2;T=N//8;c=0
    for b in itertools.product(range(N+1),repeat=2):
        v=lst[0]
        if p==2: a,y=b; trip=[(a,y,z) for z in lst]
        elif p==0: y,z=b; trip=[(a,y,z) for a in lst]
        else: a,z=b; trip=[(a,y,z) for y in lst]
        if b[0]%2!=par or (b[0]+b[1]+v)%2: continue
        if p<2 and not 1<=b[1]<=H: continue
        good=True
        for a,y,z in trip:
            a1=(a+y-z)//2;y2=(a+y+z)//2
            if not(0<=a1<=N and 0<=y2<=N): good=False;break
            g=(z-y+a)//2
            k=sum(1 for t in range(-H,H+1) if t and 0<=a1-t<=N and 0<=y-t<=N and 1<=abs(g+t)<=H)
            if k<N/10: good=False;break
        c+=good
    return c/N**2
N=80
for p in range(3):
    top=N//2 if p==2 else N
    for s in (0,1):
        lo=[v for v in range(1 if p==2 else 0,top+1) if v%2==s]; 
        print("S4 full sets N=80 part",p,"parity",s,": share of pairs, list = all",len(lo),"elements:",["%.3f"%s4(N,p,lo,q) for q in (0,1)])
# (iv) Lemma 1 numerically with a planted deletion, several leaves per number
for N,den in ((300,.7),(600,.7)):
    H=N//2;g=lambda x:min(N,x+H)-max(0,x-H)
    S=[[x for x in range(N+1) if R.random()<den*g(x)/N] for _ in range(2)]+[[l for l in range(1,H+1) if R.random()<den*(N+1-l)/N]]
    S=[s[:] for s in S]; m=min(map(len,S)); S=[R.sample(s,m-6) for s in S]
    ix=[{v:i+k*(m-6) for i,v in enumerate(s)} for k,s in enumerate(S)];M=3*(m-6);L=np.zeros((M,M));E=[]
    for a in S[0]:
        for y in S[1]:
            l=abs(a-y)
            if l in ix[2]: E.append((ix[0][a],ix[1][y],ix[2][l],1/(g(a)*g(y)*(N+1-l))))
    sc=M/3/sum(e[3] for e in E)
    for i,j,k,w in E:
        for p in(i,j,k):
            for q in(i,j,k): L[p,q]+=w*sc
    beta=1-np.diag(L); f=np.linalg.pinv(L,rcond=1e-9)@beta
    deg=np.zeros(M);xs=[]
    for i,j,k,w in E:
        x=w*sc*(1+f[i]+f[j]+f[k]);xs.append(1+f[i]+f[j]+f[k])
        for p in(i,j,k):deg[p]+=x
    print("Lemma 1, N =",N,": max|beta| %.2f, corrected totals off by %.1e, factors x/w in [%.2f, %.2f]; third eigenvalue %.3f"%(abs(beta).max(),abs(deg-1).max(),min(xs),max(xs),np.linalg.eigvalsh(L)[2]))
