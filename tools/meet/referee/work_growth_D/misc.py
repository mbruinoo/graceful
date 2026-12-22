"""Referee D, own code: Q_k, the counting bound in closed form, zigzag cycles, the referee-A recurrence, and A's bound against B's."""
from fractions import Fraction as F
import math
def Qset(k):
    pts=set()
    for j in range(1,k+1):
        for m in range(2**j):
            a,b=1,0                                     # x -> s(2x-1) on [0,1]
            for i in range(j):
                s=1 if m>>i&1 else -1; a,b=2*s*a,s*(2*b-1)
            pts.add(F(b,1-a))
    assert all(0<=x<=1 for x in pts); return pts
if __name__=='__main__':
    Q=[0]+[len(Qset(k)) for k in range(1,11)]; print("Q_k",Q[1:]); assert all(Q[k]<=2**(k+1)-2 for k in range(1,11))
    # largest N allowed by N^2 <= Q^2 (6(l-1)N+7): A+1 for l=2, A for l>=3, with A=6Q^2(l-1); so n <= A+2 always
    for k in range(1,11):
        for l in range(2,40):
            A=6*Q[k]**2*(l-1); ok=lambda N:N*N<=Q[k]**2*(6*(l-1)*N+7); B=A+(l==2); assert ok(B) and not ok(B+1)
    print("largest path (nodes) not excluded by the counting step, k=1..6:",[6*Q[k]**2+2 for k in range(1,7)])
    # zigzag, from the drawing: 0,N,1,N-1,...  ; +r leaves of v beyond slot N
    def longest(par):
        N=len(par)-1; pi=[0]+[abs(c-par[c]) for c in range(1,N+1)]; assert sorted(pi)==list(range(N+1)); seen=[0]*(N+1); L=0
        for c in range(1,N+1):
            l=0
            while not seen[c]: seen[c]=1; c=pi[c]; l+=1
            L=max(L,l)
        return L
    def zig(N,r=0):
        s=[]; lo,hi=0,N
        while lo<=hi:
            s.append(lo); lo+=1
            if lo<=hi: s.append(hi); hi-=1
        p=[0]*(N+1+r)
        for x,y in zip(s,s[1:]): p[y]=x
        return p
    def order(M):
        r=1;x=2%M
        while x not in (1%M,(-1)%M): x=2*x%M; r+=1
        return r
    assert all(longest(zig(N))==order(2*N-1) for N in range(1,1200)); print("zigzag = order of 2 mod 2N-1 up to sign, N=1..1199: ok")
    print("N=2^m, m=0..14:",[longest(zig(2**m)) for m in range(15)]); print("same with 1, 2, 5 extra leaves on v, m=4:",[longest(zig(16,r)) for r in(1,2,5)])
    def bent(N,a):
        s=[]; lo,hi=0,N
        while lo<=hi:
            if lo!=a: s.append(lo)
            lo+=1
            if lo==a and lo<=hi: pass
            if lo<=hi and s[-1]!=hi and (lo-1)!=a: s.append(hi); hi-=1
        p=[0]*(N+1)
        for x,y in zip(s,s[1:]): p[y]=x
        p[a]=0; return p
    print("bent zigzag N=4^m+1, m=1..7:",[(4**m+1,longest(bent(4**m+1,(4**m+2)//3))) for m in range(1,8)])
    # referee A, step 5: U_0=4/3, U_t=4/3+1+4U_(t-1) against 5/9(4^(t+1)-1)
    U=F(4,3)
    for t in range(40): assert U<=F(5,9)*(4**(t+1)-1); U=F(7,3)+4*U
    print("A step 5 recurrence ok")
    H=lambda q:sum(1/i for i in range(1,q+1)) if q<10**5 else math.log(q)+.5772156649
    # least n for a path (C=6) in A: H(J)>(5/9)4^k*6 ; log10 of it, against B's 6Q^2+3
    print("path fails bound k from n about (A: log10; B: exact):",[(k,round((5/9*4**k*6-.5772)/math.log(10)+math.log10(2),1),6*Q[k]**2+3) for k in range(1,7)])
