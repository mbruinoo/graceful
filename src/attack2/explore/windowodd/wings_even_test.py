from wings import match
def cases(m,t):
    out=[]; X=list(range(m+1,m+t+1)); Xs=set(X)
    for u in range(0,t//2+1):
        n=t-2*u
        if (t-u)%2==0 or n<1: continue
        h=(t-u-1)//2
        for c0 in range(m,m+t+1-n):
            A=t+u-c0-n-1; lo,hi=A+n+1-h,A+n+1+h
            if lo<1 or hi>t+u: continue
            G=[A+n+2-u+2*j for j in range(u)]
            Rw=sorted(set(range(1,t+u+1))-set(range(lo,hi+1)))
            WX=[x for x in X if not (c0<x<=c0+n)]
            s=match(G+[3*t+1-g for g in G],WX,Rw)
            if s is not None: out.append((u,c0))
    return out
for m in range(2,6):
    print(m,[(2*t,cases(m,t)) for t in range(2*m+1,3*m+3)])
