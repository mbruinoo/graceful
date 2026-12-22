# T'_b: v with b leaves and x; x with c; c with b leaves. Line Z against the other two lines (A, H): brackets that differ, ready at x or not.
def ready(E,n):
    N=n-1;R=set()
    for s in range(1,N+2):
        X=[y-x for x,y in E if x<s<=y]
        if X and min(X)!=N-len(X)+1: continue
        d=N+1-len(X); R|={s-d} if s-d>=0 else set(); R|={s+d-1} if s+d-1<=N else set()
    return R
for b in range(2,60):
    N=2*b+2
    Z=[(0,a) for a in range(3,2*b+2,2)]+[(0,N),(2,N),(1,2)]+[(2,y) for y in range(4,2*b+1,2)]
    A=[(0,a) for a in range(b+2,N+1)]+[(1,y) for y in range(2,b+3)]
    H=[(0,a) for a in range(b+2,N+1)]+[(b+1,N)]+[(y,b+1) for y in range(1,b+1)]
    for L in(Z,A,H): assert sorted(y-x for x,y in L)==list(range(1,N+1))
    dA,dH=N-len(set(Z)&set(A)),N-len(set(Z)&set(H))
    assert min(dA,dH)==3*b//2,(b,dA,dH)
    assert (N in ready(Z,N+1))==(b%2==1) and N in ready(H,N+1) and b+2 in ready(A,N+1)
print("Z: nearest other line at floor(3b/2) brackets, b = 2..59; ready at x exactly when b is odd")
