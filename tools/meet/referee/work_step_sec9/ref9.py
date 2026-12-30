# referee checks for section 9 of step_B_30dec.md (A-cordial); own code, stdlib only
import itertools as it, random, math, sys
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)

class G:
    def __init__(s,*mods):
        s.mods=mods; s.el=list(it.product(*[range(d) for d in mods])); s.k=len(s.el)
        s.ix={e:i for i,e in enumerate(s.el)}
        s.add=[[s.ix[tuple((a+b)%d for a,b,d in zip(x,y,mods))] for y in s.el] for x in s.el]
        s.neg=[next(j for j in range(s.k) if s.add[i][j]==0) for i in range(s.k)]
        s.exp=math.lcm(*mods)
    def mul(s,c,a): return s.ix[tuple(c*v%d for v,d in zip(s.el[a],s.mods))]
    def sum(s,pairs):
        r=0
        for c,a in pairs: r=s.add[r][s.mul(c,a)]
        return r

def echelon(vecs):
    "integer row echelon basis: {pivot: row}"
    B={}
    def ins(v):
        v=list(v)
        for p in range(len(v)):
            if not v[p]: continue
            if p not in B: B[p]=v; return
            r=B[p]
            while v[p]:
                q=r[p]//v[p]; r=[a-q*b for a,b in zip(r,v)]; r,v=v,r
            B[p]=r
    for v in vecs: ins(v)
    return B
def member(B,v):
    v=list(v)
    for p in range(len(v)):
        if v[p]:
            if p not in B or v[p]%B[p][p]: return False
            q=v[p]//B[p][p]; v=[a-q*b for a,b in zip(v,B[p])]
    return True
def vz(A,z,y):
    v=[0]*(2*A.k); v[y]+=1
    for zi in z: v[A.k+A.add[y][zi]]+=1
    return v
def lattice(A,d):
    gens={tuple(a-b for a,b in zip(vz(A,z,y),vz(A,z,0))) for z in it.product(range(A.k),repeat=d) for y in range(A.k)}
    return echelon(gens)
def index(A,B):
    k=A.k
    # coordinates of W: drop first of each block (unimodular on W cap Z^2k)
    rows=[r[1:k]+r[k+1:] for r in B.values()]
    E=echelon(rows)
    assert len(E)==2*k-2
    return math.prod(abs(E[p][p]) for p in E)

def randtree(n,kind):
    par=[None]+[ (i-1 if (kind=='path' and random.random()<.95) else random.randrange(i)) for i in range(1,n)]
    if kind=='regular':   # every internal node has s children, gives common divisors of deg-1
        s=random.choice([2,3,4,6])
        n=1+(s+1)+s*random.randrange(1,8)
        par=[None]+[0]*(s+1); leaves=list(range(1,s+2))
        while len(par)<n:
            p=leaves.pop(random.randrange(len(leaves)))
            for _ in range(s): leaves.append(len(par)); par.append(p)
        n=len(par)
    return n,[(par[i],i) for i in range(1,n)]

def balanced(A,n,dchoice):
    k=A.k; a,b=divmod(n,k)
    N=[a]*k
    B=[0]+random.sample(range(1,k),b-1) if b else []
    for e in B: N[e]+=1
    M=N[:]; M[0]-=1
    return N,M
def isbal(v): return max(v)-min(v)<=1
def anybal(k,t):
    a,b=divmod(t,k); v=[a]*k
    for e in random.sample(range(k),b): v[e]+=1
    return v

GROUPS=[(2,2),(2,4),(2,2,2),(3,3),(2,6),(4,4),(3,6),(2,2,4),(5,5),(6,),(5,)]
print("lattice index (expected k)")
for m in GROUPS:
    A=G(*m)
    for d in (1,2):
        if d==2 and A.k>18: continue
        i=index(A,lattice(A,d)); print(" ",m,d,i); assert i==A.k

print("balanced choice, all n, all groups")
ALL=[(q,) for q in range(2,41)]+GROUPS+[(2,2,2,2),(2,8),(3,9),(2,2,2,2,2),(7,7)]
c=0
for m in ALL:
    A=G(*m)
    for n in range(2,6*A.k+3):
        for _ in range(3):
            N,M=balanced(A,n,1); c+=1
            assert isbal(N) and isbal(M) and sum(N)==n and sum(M)==n-1 and min(M)>=0
            assert A.sum(zip(N,range(A.k)))==A.sum(zip(M,range(A.k)))
print(" ok",c)

print("(C) against true membership")
for m in GROUPS:
    A=G(*m); k=A.k
    Ls={d:lattice(A,d) for d in (1,2) if not (d==2 and k>18)}
    tot=ins=bad=dbig=fail=ctl=0
    for trial in range(600):
        n,E=randtree(random.randrange(5,50),random.choice(['unif','path','regular','regular']))
        adj=[[] for _ in range(n)]
        for a,b in E: adj[a].append(b); adj[b].append(a)
        deg=[len(x) for x in adj]
        d=random.choice(list(Ls))
        cand=[u for u in range(n) if deg[u]==d]; random.shuffle(cand)
        I=[];used=set()
        for u in cand:
            cl={u,*adj[u]}
            if d==1 and not any(v in I for v in adj[u]): I.append(u)
            if d==2 and not cl&used: I.append(u); used|=cl
        if not I: continue
        R=[u for u in range(n) if u not in I]
        g=math.gcd(A.exp,*[deg[u]-d for u in R]); dbig+=g>1
        if d==2: assert g==1
        dA={A.mul(g,a) for a in range(k)}
        if d==1: N,M=balanced(A,n,1)
        else: N,M=anybal(k,n),anybal(k,n-1)
        need=A.add[A.sum(zip(M,range(k)))][A.neg[A.mul(d,A.sum(zip(N,range(k))))]]
        if need not in dA: fail+=1
        for _ in range(6):
            x=[random.randrange(k) for _ in range(n)]
            for u in I: x[u]=0
            V=[0]*(2*k)
            for u in range(n): V[x[u]]+=1
            for a,b in E: V[k+A.add[x[a]][x[b]]]+=1
            D=[s-t for s,t in zip(N+M,V)]
            true=member(Ls[d],D)
            lhs=A.sum((deg[u]-d,x[u]) for u in R)
            tot+=1; ins+=true; bad+=true!=(lhs==need); ctl+=true!=(lhs==0)
    print(" ",m,"cases",tot,"inside",ins,"disagree",bad,"trees with d>1",dbig,"need not in dA",fail,"control(need=0) disagree",ctl)
    assert bad==0 and fail==0
