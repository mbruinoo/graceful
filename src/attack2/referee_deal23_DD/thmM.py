import random, sys
sys.path.insert(0,'.')
from rows import *
from collections import Counter
def min_atom(ms):
    """return a smallest-cardinality nonempty zero-sum sub-multiset (as list) of list ms (nonzero ints, total sum 0)"""
    cnt=Counter(ms); vals=sorted(cnt)
    # BFS by cardinality over sums with multiplicity bounds: DP over (value index) storing reachable (size,sum)->choice
    best=None
    # simple: iterate size s=2.. ; DP[i][(c,sum)] reachable
    maxc=len(ms)
    reach=[{(0,0):None}]
    for v in vals:
        nxt={}
        for (c,s),_ in reach[-1].items():
            for t in range(cnt[v]+1):
                key=(c+t,s+t*v)
                if key not in nxt: nxt[key]=(c,s,t)
        reach.append(nxt)
    bestc=None
    for (c,s) in reach[-1]:
        if s==0 and c>0 and (bestc is None or c<bestc): bestc=c
    # backtrack
    c,s=bestc,0; res=[]
    for i in range(len(vals),0,-1):
        pc,ps,t=reach[i][(c,s)]
        res+=[vals[i-1]]*t; c,s=pc,ps
    return res
def atoms(ms):
    ms=list(ms); out=[]
    while ms:
        a=min_atom(ms); out.append(a)
        c=Counter(ms); c.subtract(Counter(a)); ms=[x for x,k in c.items() for _ in range(k)]
    return out
def lemmaZ(A, rnd=random):
    """greedy order: positive if running sum<=0, else negative. returns rho on [1,maxA-minA]"""
    pos=[x for x in A if x>0]; neg=[x for x in A if x<0]
    rnd.shuffle(pos); rnd.shuffle(neg)
    P=max(A); N=min(A)
    s=0; seq=[0]; order=[]
    while pos or neg:
        if s<=0:
            a=pos.pop()
        else:
            a=neg.pop()
        s+=a; seq.append(s); order.append(a)
    assert s==0 and len(set(seq[:-1]))==len(seq)-1, ("not minimal / repeated partial sum",A)
    assert all(N+1<=z<=P for z in seq)
    n=P-N
    rho=list(range(1,n+1))
    for a,b in zip(seq[:-1],seq[1:]):
        rho[a-N-1]=b-N          # point s -> position s-N (so interval [N+1,P] -> [1,n])
    assert sorted(rho)==list(range(1,n+1))
    return rho
def thmM(J, extras_by_shift, M0, rnd=random):
    """J=2k+1; extras_by_shift: dict t->(M_t-b0) for t!=0 ; M0 = size of middle hub.
    returns (stems, z, b0)"""
    k=(J-1)//2
    b0=2 if (J%4==3 and J>=7) else 1
    E=[t for t,e in extras_by_shift.items() for _ in range(e)]
    assert sum(E)==0
    ats=atoms(E)
    z=sum(max(a)-min(a)-len(a) for a in ats)
    assert M0-b0>=z, "M0 too small"
    rows=[lemmaZ(a,rnd) for a in ats]
    rows += [[1]]*(M0-b0-z)       # fixed points: zero jumps
    base=base_(J,b0)
    p,c=2*J,J
    if J==3: p,c=5,3
    st=apply_rows(base,p,c,rows)
    sizes=[b0+extras_by_shift.get(t,0) for t in range(-k,k+1) if t!=0]+[M0]
    return st,z,sizes
