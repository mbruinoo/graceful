# big.py N COUNT [D] : slot sets of large random branches, lower bound from the rules of src/e2e (imported, not edited), against the parity form of the balance rule.
import sys,random,time
from math import gcd
sys.path.insert(0,'../e2e')
from slots import *
from models import gen,KINDS
from concurrent.futures import ProcessPoolExecutor
def cubic(n,r,D):                     # random growth, every node at most D edges, root at most D-1
    A=[[]];free=[0]
    while len(A)<n:
        u=r.choice(free);A.append([u]);A[u].append(len(A)-1);free.append(len(A)-1)
        if len(A[u])>=D-(u==0): free.remove(u)
    return A,0
def parity(T,b,S):
    """slots allowed by the balance rule modulo m = gcd of (deg - 1) over inner nodes other than b; degrees inside the branch"""
    f,g=T.far[b],T.near[b];w=[];st=list(T.ch[b])
    while st:
        u=st.pop();st+=T.ch[u]
        if T.ch[u]: w.append((len(T.ch[u]),T.col[u]==T.col[b]))
    r=len(T.ch[b])-1;m=0
    for k,_ in w: m=gcd(m,k)
    if m<2: return (1<<f)-1
    # doubled places are = f-1 or g-1 mod 2, so the sum over the others = m*(sum of (k/m)(side-1)) mod 2m
    c=sum(k*((f if s else g)-1) for k,s in w)
    return sum(1<<t for t in range(f) if (r*(2*t-f+1)+c)%(2*m)==0)
def job(a):
    kind,n,i=a;r=random.Random(kind+str(n)+'s'+str(i))
    A,v=cubic(n,r,int(kind[3:])) if kind[:3]=='deg' else gen(kind,n,r)
    A=[list(x) for x in A]+[[v]];A[v].append(n);T=mk(A,n);t0=time.time();s=Slots(T,random.Random(1));S=s.S[v];f=T.far[v];P=parity(T,v,S);assert S&~P==0
    miss=[t for t in range(f) if (P&~S)>>t&1];return kind,n,f,bin(P).count('1'),miss,max(len(x) for x in A),time.time()-t0
if __name__=='__main__':
    n,c=int(sys.argv[1]),int(sys.argv[2]);K=['deg3','deg4','deg5']+list(KINDS)
    with ProcessPoolExecutor(int(sys.argv[3]) if len(sys.argv)>3 else 2) as ex: D=list(ex.map(job,[(k,n,i) for k in K for i in range(c)]))
    for k in K:
        l=[d for d in D if d[0]==k]
        def cl(d): m=d[4];f=d[2];e={0,f-1};mid={(f-1)/2};return 'all' if not m else 'none' if len(m)==d[3] else 'ends' if set(m)<=e else 'mid' if set(m)<=mid else 'mid+ends' if set(m)<=e|mid else 'more'
        q={}
        for d in l: q[cl(d)]=q.get(cl(d),0)+1
        print('%-12s n %d: slots %.1f%%, sets %s, %.1fs each'%(k,n,100*(1-sum(len(d[4]) for d in l)/max(1,sum(d[3] for d in l))),q,sum(d[6] for d in l)/len(l)),flush=True)
