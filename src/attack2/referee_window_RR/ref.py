import sys
sys.path.insert(0,'/home/user/graceful/src/attack2/explore/cpsum')
from cpsum import solve as cp_solve
from collections import Counter

def defcheck(m,k,legs):
    if len(legs)!=k: return False
    labs=[i for i,o in legs]+[o for i,o in legs]
    if sorted(labs)!=list(range(m+1,m+2*k+1)): return False
    ds=[abs(i-o) for i,o in legs]
    if sorted([i for i,o in legs]+ds)!=list(range(m+1,m+2*k+1)): return False
    return all(d<i for (i,o),d in zip(legs,ds))

def E(m,u,sig=None):
    t=2*m+1+u; n=2*m+1-u
    sig=sig or cp_solve(m,u)
    beta={}
    for i in range(1,u+1):
        beta[m+2*i]=m+i
        beta[3*t+1-m-2*i]=m+t+1-i
    for i in range(1,n+1):
        beta[t+u+i]=m+u+n+1-sig[i]
    mu=lambda r:3*t+1-r
    assert set(beta)==set(beta[mu(p)] and mu(p) for p in beta)  # P mirror invariant
    legs=[]
    for p,x in beta.items():
        legs.append((m+t+p-x, m+t+p))            # (inner, outer)
        a=beta[mu(p)]                            # alpha(p)
        legs.append((a+m+t+p, a))                # outer a, d = m+t+p
    return legs, (t,n,beta)

def R3(m):
    K=2*m+1; legs=[]
    for i in range(-m,m+1):
        c=i+m+1
        phi=(c+m+1 if c<=m else c-m)-(m+1)
        legs+= [(3*K+i+phi,K+i),(6*K+i+phi,2*K+i),(5*K+i+phi,4*K+i)]
    return legs

def identities(m,u,sig):
    t=2*m+1+u; n=2*m+1-u; c=n+1
    G={m+2*i for i in range(1,u+1)}
    R=lambda a,b:set(range(a,b+1))
    ok={}
    core={(2*u-m-1)+i+sig[i] for i in range(1,n+1)}
    ok['core=[u+1,t]\\G']= core==R(u+1,t)-G and len(core)==n
    ok['sumset']= sorted(i+sig[i] for i in sig)==sorted(R(c-m,c+m)-set(range(c-u+1,c+u,2)))
    ok['G sub [u+1,t]']= G<=R(u+1,t)
    D=set(range(1,u+1))|(R(u+1,t)-G)|R(t+u+1-u,t+u)
    ok['D=[1,t+u]\\G']= D==R(1,t+u)-G
    mu=lambda r:3*t+1-r
    Pm=R(t+u+1,2*t-u); muG={mu(g) for g in G}
    P=G|Pm|muG
    ok['P mirror']= {mu(p) for p in P}==P and len(P)==t
    muD={mu(d) for d in D}
    parts=[D,P,muD]
    ok['tiling']= sum(map(len,parts))==3*t and set().union(*parts)==R(1,3*t)
    img=R(m+1,m+u)|R(m+u+1,m+u+n)|R(m+t+1-u,m+t)
    ok['beta tiles X']= img==R(m+1,m+t) and len(R(m+1,m+u))+n+u==t
    # wing differences
    ok['wingG']= {m+2*i-(m+i) for i in range(1,u+1)}==R(1,u)
    ok['wingG\'']= {mu(m+2*i)-(m+t+1-i) for i in range(1,u+1)}==R(t+1,t+u)
    return ok

if __name__=='__main__':
    M=int(sys.argv[1]); nE=0; bad=[]; same=0; badid=[]
    sys.path.insert(0,'/home/user/graceful/src/attack2/explore/window')
    from even import E_legs
    from r3 import R3_legs
    for m in range(1,M+1):
        for u in range(0,m+2):
            sig=cp_solve(m,u)
            legs,_=E(m,u,sig); nE+=1
            if not defcheck(m,4*m+2+2*u,legs): bad.append(('E',m,u))
            if Counter(legs)==Counter(E_legs(m,u)): same+=1
            ok=identities(m,u,sig)
            if not all(ok.values()): badid.append((m,u,[k for k,v in ok.items() if not v]))
        l=R3(m)
        if not defcheck(m,6*m+3,l): bad.append(('R3',m))
        if Counter(l)!=Counter(R3_legs(m)): bad.append(('R3diff',m))
    print('E blocks',nE,'fail/diff',bad,'same-as-repo',same,'identity failures',badid)
