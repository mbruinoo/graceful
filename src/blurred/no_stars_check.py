"""NO_STARS.md: (1) the tripled block, K levels, from its definition; (2) the weight inequality on every graceful labelling with n <= 8
nodes; (3) how often a random labelled tree has the nodes the tip needs."""
import itertools, math
def tip(K):
    L={0};H={0};S={0}
    def use(X,x): assert x not in X,x; X.add(x)
    for t in range(1,6): use(H,t);use(S,t)
    for t in range(6,12): use(L,t);use(S,t)
    for k in range(K):
        q=3**k
        for side,i,T in (('L',4,range(8,20)),('H',7,[*range(17,28),30]),('H',20,[15])):
            A,B=(L,H) if side=='L' else (H,L)
            for r in range(q):
                use(A,q*i+r)
                for t in T: use(B,q*t+r);use(S,q*(i+t)+2*r)
    m=0
    while m in S:m+=1
    return m
for K in range(1,10):
    assert tip(K)==12*3**K
print("tripled block, levels 1..9: numbers and sums all different; sums 0 .. 12*3^K-1 all present")
tot=0;tight=0
for n in range(3,9):
    N=n-1
    # choose for each length l the edge (x,x+l); keep trees
    for st in itertools.product(*[range(N-l+1) for l in range(1,N+1)]):
        p=list(range(n)); deg=[0]*n; ok=True
        def f(a):
            while p[a]!=a:a=p[a]
            return a
        for l,x in enumerate(st,1):
            a,b=f(x),f(x+l)
            if a==b: ok=False;break
            p[a]=b;deg[x]+=1;deg[x+l]+=1
        if not ok: continue
        tot+=1
        for X in range(1,N//2+1):
            s=sum((deg[x]-2)*min(x,N-x,X) for x in range(n)); assert s<=-min(N//2,X); tight+=s==-min(N//2,X)
print("weight inequality: holds on all",tot,"graceful labellings of trees, 3..8 nodes; equality in",tight,"cases")
lam=1/math.e; p=1-sum(math.exp(-lam)*lam**j/math.factorial(j) for j in range(12))
print("random labelled tree: share of nodes with 12 or more leaves tends to P(Poisson(1/e)>=12) = %.1e"%p)
