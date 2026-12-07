import itertools, sys
from collections import Counter
def core_solutions(k,rho,lo,hi):
    for G in itertools.combinations(range(lo,hi+1),k):
        Gs=sorted(G)
        r={g:k-1-i for i,g in enumerate(Gs)}
        B=Counter(2*rho+k-2*g-r[g] for g in Gs)
        # backtrack t
        order=Gs
        def bt(i,used,rem,t):
            if i==k: yield dict(t); return
            g=order[i]
            for v in range(k):
                if v in used: continue
                s=g+v
                if rem[s]>0:
                    rem[s]-=1; used.add(v); t[g]=v
                    yield from bt(i+1,used,rem,t)
                    rem[s]+=1; used.discard(v); del t[g]
        yield from ((Gs,t) for t in bt(0,set(),B,{}))
def deal_valid(k,rho,q,Gs,t):
    M=3*q+rho; m=M+k; L=M-k
    if L<1: return False
    legs=[[0,m-t[g],2*q+g] for g in Gs]
    short=set(); 
    for l in legs: short.update(l[1:])
    if len(short)!=2*k: return False
    X=[x for x in range(m+1) if x==0 or x not in short]
    if len(X)!=L+1: return False
    sp=[];lo,hi=0,len(X)-1;tog=True
    while lo<=hi:
        if tog: sp.append(X[lo]);lo+=1
        else: sp.append(X[hi]);hi-=1
        tog=not tog
    legs.append(sp)
    labs=[v for l in legs for v in l[1:]]
    if any(v<1 or v>m for v in labs) or sorted(labs)!=list(range(1,m+1)): return False
    lens=[]
    for l in legs:
        d=[abs(l[i+1]-l[i]) for i in range(len(l)-1)]
        if any(d[i]<=d[i+1] for i in range(len(d)-1)): return False
        lens+=d
    return sorted(lens)==list(range(1,m+1))
def rng(k,rho,q,Gs):
    return q>=max(Gs)-rho and q>=rho-k+3-2*min(Gs)
if __name__=="__main__":
    W=int(sys.argv[1]) if len(sys.argv)>1 else 20
    for k in range(1,6):
        for rho in range(3):
            nsol=0;bad=[];extra=0;valid_in=0;total_in=0;maxG=-99;minG=99;qtight=0;over=0
            for Gs,t in core_solutions(k,rho,-W,W):
                nsol+=1; maxG=max(maxG,max(Gs)); minG=min(minG,min(Gs))
                for q in range(1,41):
                    R=rng(k,rho,q,Gs); V=deal_valid(k,rho,q,Gs,t)
                    if R and 3*q+rho-k>=1:
                        total_in+=1
                        if V: valid_in+=1
                        else: bad.append((k,rho,Gs,t,q))
                    if R and 3*q+rho-k<1: pass
                    if (not R) and V: extra+=1; 
                    if q>=k and not R: over.__add__(0); bad.append(("q>=k but range fails",k,rho,Gs,q))
            print(f"k={k} rho={rho} core_sols={nsol} maxG={maxG} minG={minG} range&L>=1 cases={total_in} valid={valid_in} violations={len(bad)} valid_with_range_failing={extra}",flush=True)
            for b in bad[:5]: print("  ",b)
