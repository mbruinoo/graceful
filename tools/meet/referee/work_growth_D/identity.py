"""Referee D, own code. (1) the bracket identity symbolically and for general graphs/labels; (2) random large lines; (3) graceful
graphs that are not trees.  usage: identity.py"""
import random, itertools, sympy as sp
# --- symbolic: 4*(u+w-N)^2 = 2 s_u^2 + 2 s_w^2 - 4 (u-w)^2 for one bracket, and the closed form of the sum
u,w,N,i=sp.symbols('u w N i')
assert sp.expand(4*(u+w-N)**2-2*(2*u-N)**2-2*(2*w-N)**2+4*(u-w)**2)==0
slots=sp.summation((2*i-N)**2,(i,0,N)); sq=sp.summation(i**2,(i,1,N))
assert sp.simplify(slots-N*(N+1)*(N+2)/3)==0
assert sp.simplify(slots-sq-N*(N+1)/2)==0            # sum = 1/2 S(deg-2)s^2 + S s^2 - S d^2
print("symbolic: ok")
def lhs(E,N): return sum((a+b-N)**2 for a,b in E)
def rhs2(E,N,deg,over):                              # twice the right side of referee B's identity, summed over the slots in `over`
    return N*(N+1)+sum((deg.get(x,0)-2)*(2*x-N)**2 for x in over)
def degs(E):
    d={}
    for a,b in E: d[a]=d.get(a,0)+1; d[b]=d.get(b,0)+1
    return d
random.seed(12)
# --- general labels on general graphs (repeats allowed), any reference number c
for _ in range(3000):
    n=random.randint(2,30); f=[random.randint(-50,50) for _ in range(n)]; c=random.randint(-60,60)
    E=[(a,b) for a,b in itertools.combinations(range(n),2) if random.random()<.3]
    D=degs(E); L=sum((f[a]+f[b]-c)**2 for a,b in E); R2=sum(D.get(x,0)*(2*f[x]-c)**2 for x in range(n))-2*sum((f[a]-f[b])**2 for a,b in E)
    assert 2*L==R2
print("general labels: 3000 random graphs ok")
# --- random large graceful lines (longest bracket first, union-find)
def rnd(N):
    f=list(range(N+1))
    def g(x):
        while f[x]!=x: f[x]=f[f[x]]; x=f[x]
        return x
    E=[]
    for d in range(N,0,-1):
        while True:
            a=random.randint(0,N-d)
            if g(a)!=g(a+d): break
        f[g(a)]=g(a+d); E.append((a,a+d))
    return E
for N_,T in ((30,300),(300,60),(5000,8),(100000,1)):
    for _ in range(T):
        E=rnd(N_); assert 2*lhs(E,N_)==rhs2(E,N_,degs(E),range(N_+1))
    print("random graceful lines, nodes",N_+1,":",T,"ok")
# --- graceful graphs with N brackets on slots 0..N, one of each length, connected or not: all 5040 choices at N=7 ...
def allsets(N):
    for t in itertools.product(*[range(N-d+1) for d in range(1,N+1)]): yield [(a,a+d) for d,a in enumerate(t,1)]
for N_ in range(1,8):
    c=bad=unused=0; small=None
    for E in allsets(N_):
        c+=1; D=degs(E); assert 2*lhs(E,N_)==rhs2(E,N_,D,range(N_+1))
        if len(D)<N_+1:
            unused+=1
            if 2*lhs(E,N_)!=rhs2(E,N_,D,D): bad+=1; small=small or E
    print(f"N={N_}: all {c} bracket sets satisfy it over ALL slots; {unused} leave a slot unused, {bad} of these fail when only used slots are summed; e.g. {small}")
