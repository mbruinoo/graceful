# small pieces: Gaussian moment bounds with few, skewed, tilted free nodes; (a),(b); delta=1 inequalities; q>=n/18
import numpy as np, itertools, random
from math import *
rng=np.random.default_rng(2)
# averages: exact E T^2 = (6A+9B)/36, E Q = 3 sum E s^2
w1=w2=0
for it in range(3000):
    r=int(rng.integers(1,6)); q=int(rng.integers(r+1,12)); m=int(rng.integers(2,6))
    V=rng.standard_t(2,size=(q,m,r)); p=rng.dirichlet(np.ones(m)*.4,size=q)
    Z=V-np.einsum('um,umr->ur',p,V)[:,None,:]
    G=np.einsum('um,umr,ums->rs',p,Z,Z)
    if np.linalg.eigvalsh(G).min()<1e-6: continue
    L=np.linalg.cholesky(np.linalg.inv(G)); Zt=(Z@L).reshape(-1,r); P=p.ravel()
    s=(Zt**2).sum(1); M=Zt@Zt.T; S=np.outer(s,s)
    ET2=(6*P@(M**3)@P+9*P@(S*M)@P)/36; EQ=3*P@s**2; smax=s[P>1e-12].max()
    w1=max(w1,ET2/(smax*r/2)); w2=max(w2,EQ/(3*smax*r))
print("max ET2/(s r/2)=%.3f  max EQ/(3 s r)=%.3f (both must be <=1)"%(w1,w2))
# (a),(b): mean zero, |X|<=1
a=b=0
for it in range(300000):
    m=int(rng.integers(2,5)); x=rng.uniform(-1,1,m); p=rng.dirichlet(np.ones(m)*.5); x-=p@x
    x/=max(1,np.abs(x).max()) if it%2 else np.abs(x).max()+1e-300
    m2,m3,m4=(p@x**j for j in (2,3,4)); e=p@np.exp(1j*x)
    if m4<1e-9: continue
    a=max(a,abs(np.log(e)+m2/2+1j*m3/6)/(m4/3)); b=max(b,(log(abs(e))+m2/2)/(m4/6))
print("(a) max |R|/(m4/3)=%.3f  (b) max excess/(m4/6)=%.3f"%(a,b))
# delta=1, mu<=1/2: variance and 1-|E|^2
v=c=99; done=0
while done<20000:
    k=int(rng.integers(2,13)); q=int(rng.integers(4,60)); base=rng.dirichlet(np.ones(k)*.5)
    z=rng.choice(k,size=q,p=base); cnt=np.bincount(z,minlength=k)
    mu=np.abs(np.fft.fft(cnt))[1:].max()/q
    if mu>0.5: continue
    done+=1
    y=np.arange(k); idx=(y[None,:]-y[:,None])%k
    al=rng.normal(size=k); be=rng.normal(size=k); al-=al.mean(); be-=be.mean()
    F=al[None,:]+be[idx]; v=min(v,cnt@F.var(1)/(q*(al@al+be@be)/(2*k)))
    s=10**rng.uniform(-3,0); A=-int(rng.integers(k))*y/k
    al=A+s*rng.normal(size=k); be=-A+s*rng.normal(size=k)
    ph=np.abs(np.exp(2j*np.pi*(al[None,:]+be[idx])).mean(1))**2
    D=1-ph.mean()
    if D>1e-9: c=min(c,(cnt@(1-ph))/(q*D/2))
print("delta=1 min ratios: variance %.3f, 1-|E|^2 %.3f (both must be >=1)"%(v,c))
# q >= n/18: greedy as in the text, on trees with few leaves
def greedy(adj):
    n=len(adj); col=[-1]*n; col[0]=0; st=[0]
    while st:
        u=st.pop()
        for w in adj[u]:
            if col[w]<0: col[w]=1-col[u]; st.append(w)
    L=sum(len(a)==1 for a in adj)
    if L>=n/9: return max(sum(len(adj[u])==1 and col[u]==c for u in range(n)) for c in (0,1))/n
    good={u for u in range(n) if len(adj[u])==2 and all(len(adj[w])==2 for w in adj[u])}
    best=0
    for c in (0,1):
        used=set(); cnt=0
        for u in good:
            if col[u]!=c: continue
            N={u,*adj[u]}
            if not N&used: used|=N; cnt+=1
        best=max(best,cnt)
    return best/n
worst=1
random.seed(3)
for it in range(3000):
    N=random.randint(2,60); E=[]
    deg=[0]*N; mode=it%3
    for i in range(1,N):
        while True:
            j=random.randrange(i) if mode else random.randrange(max(0,i-2),i)
            if deg[j]<3 or mode==2: break
        E.append((i,j)); deg[i]+=1; deg[j]+=1
    base=random.choice([1,2,3,4,5,6,8])
    lens=[base if it%2 else random.randint(1,base) for _ in E]
    adj=[[] for _ in range(N)]
    for (i,j),l in zip(E,lens):
        prev=i
        for s in range(l):
            nxt=j if s==l-1 else len(adj)
            if s<l-1: adj.append([])
            adj[prev].append(nxt); adj[nxt].append(prev); prev=nxt
    if len(adj)>=18: worst=min(worst,greedy(adj))
print("min q/n over trees: %.4f (must be >= %.4f)"%(worst,1/18))
