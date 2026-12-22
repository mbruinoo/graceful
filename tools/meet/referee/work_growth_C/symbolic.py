"""Symbolic and exact side checks for growth_C.md."""
import sympy as sp, math
N,s,t,u,L=sp.symbols("N s t u L",positive=True)
i=sp.symbols("i",integer=True)
# identity: 4 sum(u+w-N)^2 = 2 sum deg s_u^2 - sum (2L)^2 , with deg = 2 + (deg-2)
sq=sp.summation((2*i-N)**2,(i,0,N)); ln=sp.summation(4*i**2,(i,1,N))
print("identity constant:",sp.factor(sp.simplify((2*2*sq-ln)/4)),"  bracket rule:",sp.expand((s+t)**2+(s-t)**2-2*s*s-2*t*t)==0)
print("(deg-2) coefficient:",sp.Rational(2,4))
# step 3
l,Q=sp.symbols("l Q",positive=True)
lhs=(N**3/Q**2-N)/12; rhs=N*(N+1)/2+(l-2)*N**2/2
print("step 3:",sp.simplify((rhs-lhs)*12*Q**2/N-(Q**2*(6*(l-1)*N+7)-N**2))==0)
def Qk(k):
    ex={}
    for j in range(1,k+1): ex[j]=2**j-sum(ex[i] for i in ex if j%i==0)
    return sum(ex.values())
print("Q_k:",[Qk(k) for k in range(1,9)]," (all <= 2^(k+1)-2:",all(Qk(k)<=2**(k+1)-2 for k in range(1,60)),")")
def first(k,l):                       # least n from which a tree with at most l leaves has no line with all cycles <= k
    q=Qk(k)**2; N=6*(l-1)*q
    while N*N<=q*(6*(l-1)*N+7): N+=1
    return N+1
for k in range(2,8): print("bound",k,"fails by hand from n =",{l:first(k,l) for l in(2,3,10)})
# least K allowed by step 3 versus the closed form (1/2)log2(n/(l-1)) - 2.3, every n <= 20000 and l <= n
def K(N,l):
    k=1
    while N*N>Qk(k)**2*(6*(l-1)*N+7): k+=1
    return k
m=min((K(n-1,l)-.5*math.log2(n/(l-1)),n,l) for n in list(range(3,4000))+[2**j+e for j in range(12,60) for e in(-1,0,1)] for l in {2,3,4,5,8,13,40,n//7+2,n//3+2} if 2<=l<=n-1)
print("least K - (1/2)log2(n/(l-1)):",m)
# cycle_A theorem implied by step 3: J with H(J) > (5/9)4^k C  versus threshold 6 Q^2 (l-1) + 1.2
w=1e9
for k in range(1,5):
    for d in list(range(1,60))+[10**e for e in range(2,9)]:
        for dN in (1,2,3,10,1000):
            for ex in (0,1,2,5,50,10**4):
                if d==1 and dN==1: continue
                H=lambda q: sum(1/i for i in range(1,q+1)) if q<5000 else math.log(q)+.5772156649
                m_=ex+max(0,dN-2); C=3*H(d-1)+3*H(dN-1)+m_; leaves=m_+max(d,2)
                w=min(w,(5/9*4**k*C-1)+math.log(2)-math.log(6*Qk(k)**2*(leaves-1)+2))
print("A's size over B's size, least log ratio:",round(w,3),"(positive: A's theorem follows from B's)")
