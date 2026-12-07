# Referee AO: test Lemmas 1-5, the start inequality and b < B(m,S) on every block printed by ./tb m 1 legs...
import sys, subprocess
from collections import Counter

def Bformula(m,S):
    s=S-m
    if S%m is None: pass
    es=min(S%m, max(0,S-2*m)); t=(S-m-es)//m+1
    X=2**(t-1)*(S+m+1+es)-S if t>=1 else None
    if X is None: return None
    Nst=3*X+(-(-(7*s+4)//2))
    return max(Nst,2*S-m+2)-S

def verify(m,legs,N):
    lens=[]; seen=[]
    for P in legs:
        prev=None; last=10**9
        for v in P:
            L = m+v if prev is None else abs(v-prev)
            assert L<last, ("not decreasing",legs); last=L; lens.append(L); seen.append(v); prev=v
    assert sorted(seen)==list(range(1,N+1)), "labels"
    assert sorted(lens)==list(range(m+1,m+N+1)), "lengths"

stats=Counter()
def check(m,legs,N,ai):
    A=legs[ai]; b=len(A); S=N-b; s=S-m
    if b<2: return
    col=lambda v:N+1-v; pos=lambda v:min(v,N+1-v)
    firsts={P[0] for P in legs}
    # Lemma 1(a)
    for v in range(max(1,N-m),N+1): assert v in firsts,("1a",legs)
    dep=lambda u,w: min(u,w)+col(max(u,w))
    delta=[None,None]+[dep(A[i-2],A[i-1]) for i in range(2,b+1)]  # delta[i], i=2..b (1-indexed vertices)
    assert dep(A[0],A[1])==N+1-abs(A[1]-A[0])
    for i in range(2,b+1): assert i<=delta[i]<=i+s,("1b",legs,ai)
    stats['L1b']+=1
    assert col(A[0])<=S+1,("1c",legs)
    if N>=2*S-m+2: assert A[1]<A[0],("1c2",legs,ai); stats['L1c']+=1
    else: return
    k0=(N-2*s)//3; T=2*k0+1
    if k0<1 or T>b: return
    x=[None]+A  # 1-indexed
    for i in range(2,T):
        if i%2==0: assert x[i]<x[i-1] and x[i+1]>x[i],("alt",legs,ai,i)
    c={}; r={}
    for k in range(1,k0+2): c[k]=col(x[2*k-1])
    for k in range(1,k0+1): r[k]=x[2*k]
    for k in range(1,k0+1):
        assert c[k]<c[k+1]; assert delta[2*k]==c[k]+r[k]; assert delta[2*k+1]==r[k]+c[k+1]
        assert k<=c[k]<=k+s and k<=r[k]<=k+s,("L2bounds",legs,ai)
        if k>1: assert r[k-1]<r[k]
    assert k0+1<=c[k0+1]<=k0+1+s
    assert max(r.values())<min(x[2*k-1] for k in range(1,k0+2))
    dT=delta[T]; assert dT>=T and 3*T>=2*N-4*s-1
    stats['L2']+=1
    walls=set(x[1:T+1]); Aset=set(A)
    nonwall=[v for v in range(1,N+1) if v not in walls]
    # Lemma 3: classify nonwall
    sigma={}; pre=set()
    for v in nonwall:
        p=col(v)
        if p<c[1] or v<r[1]: pre.add(v); continue
        for k in range(1,k0+1):
            if c[k]<p<c[k+1]: sigma[v]=(r[k]+p, p)
        for k in range(1,k0):
            if r[k]<v<r[k+1]: sigma[v]=(v+c[k+1], v)
    assert len(pre)==c[1]+r[1]-2
    Adeps=set(delta[2:b+1])
    missing=[d for d in range(2,dT+1) if d not in Adeps]
    expect=sorted(list(range(2,delta[2]))+[sv for sv,_ in sigma.values()])
    assert missing==expect,("L3",legs,ai)
    for v,(sv,xx) in sigma.items(): assert sv<=2*xx+s,("L3sig",legs,ai)
    stats['L3']+=1
    holes=[v for v in range(1,N+1) if v not in Aset]
    nX=lambda X: sum(1 for v in nonwall if pos(v)<=X)
    hY=lambda Y: sum(1 for v in holes if pos(v)<=Y)
    X0=max(c[1],r[1],m+1); e=X0-m-1
    assert 0<=e<=max(0,s-m),("e",legs,ai)
    assert c[1]+r[1]<=s+2
    assert nX(X0)>=m+e,("start",legs,ai); stats['start']+=1
    for X in range(1,N):
        if 2*X+s+1>dT: break
        if X>=max(c[1],r[1]):
            assert nX(X)<=s,("L4",legs,ai,X)
            for v in nonwall:
                if pos(v)<=X: assert v in pre or (v in sigma and sigma[v][0]<=2*X+s),("L4b",legs,ai,X)
            stats['L4']+=1
        if X>=X0:
            Y=2*X+S
            assert hY(Y)>=nX(X)+m,("L5",legs,ai,X)
            assert sum(1 for v in holes if X<pos(v)<=Y)>=m
            stats['L5']+=1; stats['L5slack0']+= (hY(Y)==nX(X)+m)
            # chain step: n(Y) >= n(X)+m
            assert nX(Y)>=nX(X)+m

def run(m,short,bs):
    nb=0
    for b in bs:
        legs=list(short)+[b]
        out=subprocess.run(['./tb',str(m),'1']+[str(l) for l in legs],capture_output=True,text=True).stdout.strip().split('\n')
        N=sum(legs)
        for line in out[:-1]:
            P=[list(map(int,seg.split())) for seg in line.split('|')[:-1]]
            verify(m,P,N); nb+=1
            Bv=Bformula(m,N-b)
            if Bv is not None and m<=N-b: assert b<Bv
            for ai in range(len(P)): check(m,P,N,ai)
    return nb

if __name__=='__main__':
    fams=[(1,(2,2),range(2,12)),(1,(2,2,2),range(2,56)),(1,(2,2,3),range(2,95)),(1,(2,2,4),range(2,90)),
          (2,(2,2,2,2,2),range(2,28)),(2,(2,2,2,2),range(2,12)),(1,(1,1),range(2,30)),(1,(1,2),range(2,30)),
          (1,(1,1,1),range(2,40)),(2,(1,1,1,1),range(2,30)),(2,(1,1,2,2),range(2,30)),(2,(3,1),range(2,20)),
          (1,(3,),range(2,30)),(2,(2,2),range(2,20)),(3,(1,1,1,1,1,1,1),range(2,30)),(1,(2,4,4),range(2,60)),
          (3,(2,2,2,2,2,2,2),range(2,26)),(1,(3,3),range(2,40)),(1,(2,2,2,2),range(2,70))]
    for m,sh,bs in fams:
        before=dict(stats); nb=run(m,sh,bs)
        print(m,sh,max(bs),'blocks',nb,{k:stats[k]-before.get(k,0) for k in stats},flush=True)
    print('TOTAL',dict(stats))
