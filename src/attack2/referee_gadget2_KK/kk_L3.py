import itertools, sys
from collections import Counter
# brute force: skew realisation of P ∪ {(-1)^q1,(-2)^q2,(-3)^q3}  (P positive multiset, alpha=|P| columns, beta=q1+q2+q3 rows)
def skew_exists(P,q):
    q1,q2,q3=q; alpha=len(P); beta=q1+q2+q3
    Pc=Counter(P); wantw=Counter({1:q1,2:q2,3:q3}); wantw={k:v for k,v in wantw.items() if v}
    wantw=Counter(wantw)
    for b in itertools.combinations_with_replacement(range(beta+1),alpha):
        for c in itertools.combinations_with_replacement(range(beta+1),alpha):
            if any(b[i]>c[i] for i in range(alpha)): continue
            if Counter(c[i]-b[i] for i in range(alpha))!=Pc: continue
            w=Counter(sum(1 for i in range(alpha) if b[i]<=y<c[i]) for y in range(beta))
            if w==wantw: return True
    return False
def L3_exists(P,q,full_range=True):
    q1,q2,q3=q; alpha=len(P)
    H=max(P) if P else 0
    for order in set(itertools.permutations(P)):
        # levels x_1..x_{alpha-1} in 0..H
        for xs in itertools.product(range(H+1),repeat=alpha-1):
            x=(0,)+xs+(0,)
            mu=[0]*(alpha+2); u=[0]*(alpha+2)
            ok=True
            for i in range(1,alpha+1):
                e=order[i-1]-x[i-1]-x[i]
                mu[i]=max(0,-e); u[i]=max(0,e)
            if sum(mu)!=q3 or sum(u)!=q1: continue
            rng=range(0,alpha+1) if full_range else range(1,alpha)
            if all(mu[i]+mu[i+1]<=x[i] for i in rng): return True
    return False
if __name__=="__main__":
    maxal=int(sys.argv[1]); maxq=int(sys.argv[2])
    cnt=0;mism=0;mism2=0;ex=[];ex2=[]
    for alpha in range(1,maxal+1):
        for P in itertools.combinations_with_replacement(range(1,6),alpha):
            sP=sum(P)
            for q1 in range(0,maxq+1):
              for q2 in range(0,maxq+1):
                for q3 in range(0,maxq+1):
                    if q1+q2+q3==0: continue
                    if sP!=q1+2*q2+3*q3: continue   # X must have sum 0
                    cnt+=1
                    s=skew_exists(P,(q1,q2,q3))
                    l=L3_exists(P,(q1,q2,q3),True)
                    l2=L3_exists(P,(q1,q2,q3),False)
                    if s!=l: mism+=1; ex.append((P,(q1,q2,q3),s,l))
                    if s!=l2: mism2+=1; ex2.append((P,(q1,q2,q3),s,l2))
    print("sum-zero cases",cnt,"mismatch (range i=0..alpha)",mism,ex[:5],"mismatch (range i=1..alpha-1 only)",mism2,ex2[:5])
