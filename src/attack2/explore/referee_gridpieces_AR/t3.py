from t import *
def longlens(shorts,N):
    used={0}|{v for s in shorts for v in s}
    X=[0]+[v for v in range(N+1) if v not in used]
    s=[0]+spiral(X); return sorted(abs(s[i+1]-s[i]) for i in range(len(s)-1))
R=lambda a,b:list(range(a,b+1))
# family 1 predicted long-leg lengths
bad=[]
for L in range(1,3000):
    m=L+6;p,r=divmod(m,3);M=m-3
    if r==0: sh=[(m-2,2*p-2),(m-1,2*p),(m,2*p-3)]; pred=R(1,p-2)+[p+1,p+2]+R(p+4,M)
    elif r==1: sh=[(m-2,2*p-2),(m-1,2*p),(m,2*p-1)]; pred=R(1,p-1)+R(p+3,M)
    else: sh=[(m-2,2*p+1),(m-1,2*p-2),(m,2*p)]; pred=R(1,p-2)+[p,p+1]+R(p+4,M)
    if longlens(sh,m)!=pred: bad.append((L,m,r))
print("fam1 pred mismatch",bad[:20],len(bad))
# family 2 predicted
for k in range(1,22,2):
    res=[]
    for L in range(1,501):
        if (L+k)%3!=1: continue
        M=L+k;q=(M-1)//3;m=L+2*k
        sh=[(m-(2*r)%k,2*q+(k+1)//2-r) for r in range(k)]
        ok=True
        try:
            ll=longlens(sh,m); pred=R(1,q)+R(q+k+1,M)
            ok = ll==pred
        except Exception as e: ok=False
        res.append((L,ok,fam2(k,L,rng=range(k)) is None, q>=(k-1)//2))
    print(k,"pred-fails",[x[0] for x in res if not x[1]],"deal-fails",[x[0] for x in res if not x[2]],"q<(k-1)/2:",[x[0] for x in res if not x[3]])
