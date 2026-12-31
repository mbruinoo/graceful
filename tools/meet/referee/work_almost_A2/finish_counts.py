"""Referee A2: shares of (S2')-(S4') of ALMOST_ALL sec.4 on a real front, support of J taken from (L4) only.
Slot values and free numbers = numbers not in the front; a term with slot value = number value is left out."""
import random, sys
import numpy as np
random.seed(1)
def front(K,N):
    low={0,*range(6,12)}; high={*range(0,6)}; pl=set(range(12))
    for k in range(K):
        q=3**k
        for r in range(q):
            low.add(4*q+r); high|={t*q+r for t in range(8,20)}; pl|={s*q+2*r for s in range(12,24)}
            high.add(7*q+r); low|={t*q+r for t in [*range(17,28),30]}; pl|={s*q+2*r for s in [*range(24,35),37]}
            high.add(20*q+r); low.add(15*q+r); pl.add(35*q+2*r)
    fr=np.ones(N+1,bool); fl=np.ones(N+1,bool); fl[0]=False
    for x in low: fr[x]=False
    for x in high: fr[N-x]=False
    for p in pl: fl[N-p]=False
    return fr,fl
K=int(sys.argv[1]); N=int(sys.argv[2]); U=3**(K-1)
fr,fl=front(K,N)
def F(x): x=np.asarray(x); ok=(x>=0)&(x<=N); return ok&fr[np.clip(x,0,N)]
def J(x,y):
    x=np.asarray(x);y=np.asarray(y); d=np.abs(x-y); lo=np.minimum(x,y); hi=N-np.maximum(x,y)
    cells=(np.abs(lo//U-hi//U)<=35)&(lo<N/2)&(hi<N/2)&fl[np.clip(d,0,N)]
    return F(x)&F(y)&(d>0)&((d<=N//2)|cells)
allx=np.arange(N+1); free=allx[fr]; lens=allx[fl]; H0=N//2
print('N',N,'U',U,'31U/N %.3f'%(31*U/N),'free numbers',len(free),'free lengths',len(lens))
# S2'
m1=m2=9.
for v in free:
    y=allx; ok=J(v,y); m1=min(m1,ok.sum()/N)
    if v%2==0: m2=min(m2,(ok&(y%2==0)&(np.abs(y-v)<=H0)).sum()/N)
ml=me=9.
for l in lens:
    x=allx[:N+1-l]; ok=J(x,x+l); ml=min(ml,ok.sum()/N)
    if l%2==0: me=min(me,(ok&(x%2==0)).sum()/N)
print("S2' min share: slot/number any %.4f, even %.4f; length any %.4f, even %.4f"%(m1,m2,ml,me))
# S3': full count over p,q in all kinds; kinds: s slot,n number,l length
def thirds(kind,u,okind):
    """arrays p (odd values), list of (p value, f value) with {u,p,f} in H, f even; f not a long length"""
    out=[]
    odd=allx[1::2]
    if kind!='l':
        if okind!='l':  # p of the other point kind, f length
            f=np.abs(odd-u); ok=J(u,odd)&(f<=H0); return [(odd[ok],f[ok])]
        for s in(1,-1):
            f=u+s*odd; ok=J(u,f); out.append((odd[ok],f[ok]))
        return out
    for s in(1,-1):
        f=odd+s*u; ok=J(odd,f); out.append((odd[ok],f[ok]))
    return out
def fk(kind,pk): return ({'s','n','l'}-{kind,pk}).pop()
def s3(k1,u,k2,w):
    tot=0
    for pk in 'snl':
        if pk==k1: continue
        for qk in 'snl':
            if qk==k2 or qk==pk: continue
            ek=fk(pk,qk); f1=fk(k1,pk); f2=fk(k2,qk)
            for P,f in thirds(k1,u,pk):
                for Q,g in thirds(k2,w,qk):
                    if len(P)==0 or len(Q)==0: continue
                    sel=np.random.randint(0,len(P),4000); sq=np.random.randint(0,len(Q),4000)
                    p,q,ff,gg=P[sel],Q[sq],f[sel],g[sq]
                    def cnt(e,ok):
                        ok=ok.copy()
                        el=[(pk,p),(qk,q),(ek,e),(f1,ff),(f2,gg)]
                        for i in range(5):
                            for j in range(i):
                                a,b=el[i],el[j]
                                if (a[0]=='l')==(b[0]=='l'): ok&=a[1]!=b[1]
                        return ok.mean()*len(P)*len(Q)
                    if ek=='l': tot+=cnt(np.abs(p-q),J(p,q))
                    else:
                        pt,ln=(q,p) if pk=='l' else (p,q)
                        for s in(1,-1): tot+=cnt(pt+s*ln,J(pt,pt+s*ln))
    return tot/N/N
oddn=free[free%2==1]; oddl=lens[lens%2==1]; longl=oddl[oddl>H0]; sh=oddl[oddl<=H0]
ext=[oddn[0],oddn[1],oddn[-1],oddn[len(oddn)//2]]+[random.choice(oddn) for _ in range(5)]
el=[('s',int(x)) for x in ext]+[('n',int(x)) for x in ext]+[('l',int(x)) for x in [longl[-1],longl[-2],longl[0],sh[0],sh[-1]]+[random.choice(longl) for _ in range(4)]+[random.choice(sh) for _ in range(3)]]
best=(9,)
for i,a in enumerate(el):
    for b in el[:i+1]:
        if a==b and a[0]!='s': continue
        s=s3(*a,*b)
        if s<best[0]: best=(s,a,b)
print("S3' min share of n^2 over",len(el)*(len(el)+1)//2,"pairs of extreme and random odd u,u':",best)
# S4' : share of t for each (a,y,z) and share of pairs
def tshare(a,y,z,T):
    a1=(a+y-z)//2;y2=(a+y+z)//2;g=a-a1;t=T
    y1=a1-t;a2=y-t
    ok=J(a,y1)&J(a2,y)&J(a1,y2)&J(a1,y1)&J(a2,y2)&(t!=0)&(y1!=a2)&(np.abs(t)<=H0)&(np.abs(g+t)<=H0)
    return ok.sum()/N
Tp=np.arange(1,N//8+1)
def rng(l,h): return random.randint(int(l),int(h))
res={}; bad={}
for kind in 'lsn':
    lo=9; bd=0
    for _ in range(20000):
        if kind=='l': z=int(random.choice(lens[lens<=H0])); a=rng(3*N/8+1,5*N/8-1); y=rng(3*N/8+1,5*N/8-1)
        elif kind=='s': a=int(random.choice(np.r_[free[:30],free[-30:],random.choice(free)])); y=rng(3*N/8+1,5*N/8-1); z=rng(1,N/8)
        else: y=int(random.choice(np.r_[free[:30],free[-30:],random.choice(free)])); a=rng(3*N/8+1,5*N/8-1); z=rng(1,N/8)
        if (a+y+z)%2: continue
        a1=(a+y-z)//2;y2=(a+y+z)//2
        if len({a,y,a1,y2})<4: continue
        T=-Tp if kind=='n' and y<N/2 else Tp
        s=tshare(a,y,z,T); lo=min(lo,s)
        y1=a1-T; bd+= (~F(y1)).any()
    res[kind]=lo; bad[kind]=bd
print("S4' min share of t:",res,"| triples for which some y1 of the quoted range hits the front:",bad)
