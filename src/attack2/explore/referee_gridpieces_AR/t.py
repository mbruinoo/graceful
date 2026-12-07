import sys
def valid(legs,N):
    # legs: list of label sequences excluding centre 0
    labs=[0]
    for l in legs: labs+=l
    if sorted(labs)!=list(range(N+1)): return "labels"
    lens=[]
    for l in legs:
        p=[0]+l; d=[abs(p[i+1]-p[i]) for i in range(len(l))]
        if any(d[i]<=d[i+1] for i in range(len(d)-1)): return "decr"
        lens+=d
    if sorted(lens)!=list(range(1,N+1)): return "lengths"
    return None
def spiral(X):
    X=sorted(X); out=[]; i,j=0,len(X)-1; 
    while i<=j:
        out.append(X[j]) if False else None
        break
    seq=[];lo,hi=1,len(X)-1; turn=True
    while lo<=hi:
        if turn: seq.append(X[hi]);hi-=1
        else: seq.append(X[lo]);lo+=1
        turn=not turn
    return seq
def deal(shorts,N):
    used={0}|{v for s in shorts for v in s}
    X=[v for v in range(N+1) if v not in used]
    if len(set(v for s in shorts for v in s))!=sum(map(len,shorts)) or any(v<0 or v>N for s in shorts for v in s): return "bad"
    X=[0]+X
    return valid([spiral(X)]+[list(s) for s in shorts],N)
def fam1(L):
    m=L+6;p,r=divmod(m,3)
    if r==0: a=[(m-2,2*p-2),(m-1,2*p),(m,2*p-3)]
    elif r==1: a=[(m-2,2*p-2),(m-1,2*p),(m,2*p-1)]
    else: a=[(m-2,2*p+1),(m-1,2*p-2),(m,2*p)]
    return deal(a,m)
def fam2(k,L,off=1,sgn=1,rng=None):
    M=L+k;q,rho=divmod(M,3);m=L+2*k
    assert rho==1
    sh=[]
    for r in (rng or range(1,k+1)):
        g=(k+1)//2-r; t=(2*r)%k
        sh.append((m-t,2*q+g))
    return deal(sh,m)
if __name__=="__main__":
    bad=[L for L in range(1,5001) if fam1(L)]
    print("fam1 fails",bad[:40],len(bad))
    for k in range(3,22,2):
        f=[L for L in range(1,501) if (L+k)%3==1 and fam2(k,L)]
        print(k,f)
