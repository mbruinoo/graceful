# Referee KK: own implementations from the text of gadget2/REPORT.md
from collections import Counter
import sys, itertools

def jumps(rho):  # rho: list, rho[i-1] = image of i, values 1..D
    D=len(rho)
    assert sorted(rho)==list(range(1,D+1)), "not a permutation"
    return Counter(rho[i]-(i+1) for i in range(D))

def P(b): return Counter({**{j:1 for j in range(1,b+1)}, **{-j:1 for j in range(1,b+1)}})
def R(n): return Counter(n-1-2*i for i in range(n))
def scale(C,k): return Counter({k*x:v for x,v in C.items()})
def Fms(p,q):
    return scale(P(p),2)+R(2*q)
def Q(O):
    c=Counter()
    for b in O: c+=P(b)
    return c

def concat(*perms):
    out=[];off=0
    for pr in perms:
        out+= [x+off for x in pr]; off+=len(pr)
    return out
def interleave(r1,r2):
    # even-jump perm from two perms of equal size m: odd pos 2i-1 -> 2r1(i)-1, even 2j -> 2 r2(j)
    assert len(r1)==len(r2)
    m=len(r1); out=[0]*(2*m)
    for i in range(m):
        out[2*i]=2*r1[i]-1
        out[2*i+1]=2*r2[i]
    return out
def double(r): return interleave(r,r)
def reversal(n): return list(range(n,0,-1))

# Lemma 21.11 (own implementation from the statement/proof)
def skew_perm(b,c,beta):
    a=len(b)
    D=a+beta
    rho=[0]*(D+1)
    for i in range(1,a+1):
        s=i+b[i-1]; t=i+c[i-1]
        rho[s]=t
    for y in range(beta):
        x=y+1+sum(1 for i in range(a) if b[i]<=y)
        l=y+1+sum(1 for i in range(a) if c[i]<=y)
        rho[x]=l
    return rho[1:]
def ferrers_perm(cols):  # cols nondecreasing column heights, b=0
    cols=sorted(cols); beta=cols[-1]
    return skew_perm([0]*len(cols),cols,beta)

def conj(l):
    return [sum(1 for x in l if x>=j) for j in range(1,max(l)+1)]

def thm1_perm(a):
    lam=list(range(a+1,1,-1))            # (a+1,...,2)
    mu=list(range(a,0,-1))+[1]           # (a,...,1,1)
    r1=ferrers_perm(conj(lam))           # positives lam', negatives lam
    r2=ferrers_perm(conj(mu))
    assert len(r1)==len(r2)==2*a+1
    return interleave(r1,r2)

# F(p,q) constructions (Section 3), own indexing
def mult3(t, which):
    if which==1:
        N=3*t+1; return [(3*x)%N for x in range(1,3*t+1)]
    N=3*t+2; return [(3*x)%N for x in range(1,3*t+2)]
def pairing_to_perm(N,pairs):
    r=list(range(1,N+1))
    for u,v in pairs: r[u-1]=v; r[v-1]=u
    return r
def q1_even(k):  # p=2k+2, q=1
    N=4*k+6; pairs=[]
    for i in range(1,k+2): pairs.append((1+i,N+1-i))
    r=list(range(1,N+1))
    for u,v in pairs: r[u-1]=v; r[v-1]=u
    lo,hi=k+3,3*k+3
    for x in range(lo,hi+1): r[x-1]=lo+hi-x
    c=2*k+3; r[c-1]=1; r[0]=c
    r[3*k+3]=3*k+5; r[3*k+4]=3*k+4
    return r
def q1_odd(k):   # p=2k+1,q=1,k>=1
    N=4*k+4; r={}
    r[1]=2*k+1
    for x in range(2,k+3): r[x]=N+2-x
    for x in range(k+3,2*k+2): r[x]=N-x
    for x in range(3*k+4,4*k+4): r[x]=N-x
    for x in range(2*k+2,3*k+2): r[x]=N-2-x
    r[3*k+2]=3*k+3; r[3*k+3]=3*k+2
    r[N]=2*k+2
    return [r[i] for i in range(1,N+1)]   # KeyError if domain not covered
def holechain(q):  # p=2q-2
    N=6*q-4; r=list(range(1,N+1))
    for x in range(1,2*q-1): r[x-1]=2*q-1-x
    lo,hi=2*q,6*q-4
    for x in range(lo,hi+1): r[x-1]=lo+hi-x
    c=(lo+hi)//2; pt=2*q-1
    r[pt-1]=c; r[c-1]=pt
    return r

def F_perm(p,q):
    """return (perm, name) for proved cases, else None"""
    if p==0: return reversal(2*q),"p=0"
    if q==p or q==p+1:
        # P_{2p} / P_{2p+1}: use multiplication-free: shuffle of Lemma 21.4; build via explicit rows
        return None,"trivial-shuffle"
    return None,None

# trivial cases: P_a as punctured interval  (Lemma 21.4): hubs t in [-r,r]\{0} -> k=2r ; but P_a=[-a,a]\{0}, k=2a, r=a
def shuffle_P(a):  # permutation of [1,2a] with jumps P_a: sigma=t,pi=2t for t>0 ; sigma=t+2r+1, pi=2t+2r+1 for t<0 (r=a)
    r=a;k=2*a;rho=[0]*(k+1)
    # Lemma 21.4: sigma, pi bijections of [1,k], pi-sigma=t: rho(sigma)=pi
    for t in range(-r,r+1):
        if t==0: continue
        if t>0: s,p_=t,2*t
        else: s,p_=t+2*r+1,2*t+2*r+1
        rho[s]=p_
    return rho[1:]
def shuffle_P_odd(a): # P_{2p+1} = punctured interval too (a=2p+1) same function
    return shuffle_P(a)

def build_F(p,q):
    if p==0: return reversal(2*q),"p=0"
    if q==p: return shuffle_P(2*p),"q=p"
    if q==p+1: return shuffle_P(2*p+1),"q=p+1"
    if p==2*q: return mult3(2*q,1),"x3 mod 3t+1, t=2q"
    if p==2*q-1: return mult3(2*q-1,2),"x3 mod 3t+2, t=2q-1"
    if q==1 and p%2==0: return q1_even((p-2)//2),"q1 even"
    if q==1 and p%2==1 and p>=3: return q1_odd((p-1)//2),"q1 odd"
    if p==2*q-2: return holechain(q),"hole chain"
    return None,None

if __name__=="__main__":
    N=int(sys.argv[1]) if len(sys.argv)>1 else 100
    # Theorem 1
    bad=0
    for a in range(1,N+1):
        r=thm1_perm(a)
        if jumps(r)!=scale(Q([a,a+1]),2): bad+=1; print("THM1 FAIL",a)
    print("Theorem1: a=1..%d, fails=%d"%(N,bad))
    # F cases
    stat=Counter(); fails=[]; unc=[]
    for p in range(0,N+1):
        for q in range(1,N+1):
            r,name=build_F(p,q)
            if r is None: unc.append((p,q)); continue
            try:
                ok = jumps(r)==Fms(p,q)
            except AssertionError:
                ok=False
            stat[name]+=1
            if not ok: fails.append((p,q,name))
    print("F proved cases built:",dict(stat)); print("F fails:",fails[:20],len(fails))
    print("F not covered (p,q<=%d): %d"%(N,len(unc)))
    # smallest uncovered
    print("smallest uncovered by (p+q,p):",sorted(unc,key=lambda t:(t[0]+t[1],t[0]))[:12])
