"""BEYOND.md: the exact identity, the cone law, and longest-first growth in a tree whose inner nodes all have 3 neighbours.  Standard library + networkx."""
import random,math,itertools,networkx as nx
from fractions import Fraction as F
random.seed(5)
# 1. identity: sum (2-deg)x(N-x) = N(N-1)/4 + 1/2 sum (p+q-N)^2, on all graceful labellings of all trees with 2..8 nodes
cnt=0
def labellings(T):
    n=len(T);N=n-1;order=list(nx.bfs_tree(T,0));par={t:s for s,t in nx.bfs_edges(T,0)};lab={}
    def go(i,used,L):
        if i==n: yield dict(lab);return
        v=order[i]
        for x in range(n):
            if x in used: continue
            if i:
                l=abs(x-lab[par[v]])
                if l in L: continue
            lab[v]=x;yield from go(i+1,used|{x},L|({l} if i else set()));del lab[v]
    yield from go(0,frozenset(),frozenset())
for n in range(2,9):
    for T in nx.nonisomorphic_trees(n):
        N=n-1
        for f in labellings(T):
            assert 4*sum((2-T.degree(v))*f[v]*(N-f[v]) for v in T)==N*(N-1)+2*sum((f[a]+f[b]-N)**2 for a,b in T.edges());cnt+=1
print('identity: right for all',cnt,'graceful labellings of the trees with 2 to 8 nodes')
# 2. cone law, uniform theta on [1/2-k,1/2+k]
for lam,k in((.5,.2),(.1,.04),(.01,.004)):
    M=20000;th=[.5-k+2*k*(i+.5)/M for i in range(M)];E=lambda g:sum(map(g,th))/M
    D=E(lambda t:1/t);a=(1+(2*lam-1)*(D-1))/(2*D);p=lambda t:a+.5-t
    e1=E(lambda t:p(t)/t)-lam*(D-1);e2=E(lambda t:p(t)/(1-t))-(1-(1-lam)*(D-1))
    print('cone law, leaves %.2f, half-width %.3f: D = %.5f, inner share %.4f, errors %.1e %.1e, smallest part %.4f'%(lam,k,D,(1-lam)*(D-1),e1,e2,min(p(.5-k),p(.5+k),1-2*a)))
# 3. growth: places 0,1,2,... in turn; one end already placed (inner node, at most cap neighbours), the other end a new number
def grow(Z,cap,kap,seed):
    rnd=random.Random(seed);deg=[{0:1},{0:1}];opts=[]
    for z in range(1,Z):
        O=[(s,x) for s in(0,1) for x,d in deg[s].items() if d<cap and x<=z and z-x not in deg[1-s]]
        if not O: return z,opts
        opts.append(len(O))
        C=[(s,x) for s,x in O if abs(2*x-z)<=kap*z] or O
        s,x=rnd.choice(C);deg[s][x]+=1;deg[1-s][z-x]=1
    return Z,opts
for cap in(2,3,4):
    for kap in(.1,.3):
        r=[grow(1500,cap,kap,q) for q in range(8)]
        print('growth, inner nodes with',cap,'neighbours, half-width',kap,': longest lengths without a gap',[a for a,_ in r],' choices at the last tenth (mean)',[round(sum(o[-len(o)//10:])/max(1,len(o[-len(o)//10:]))) for _,o in r])
# 4. the same growth with holes filled in time: inner nodes have exactly 3 neighbours.  Greedy: oldest hole and oldest half-finished node first.
def front(Z,seed,noise):
    rnd=random.Random(seed);deg=[{0:1},{0:1}];worst=0
    for z in range(1,Z):
        best=None
        for s in(0,1):
            for x,d in deg[s].items():
                y=z-x
                if d<3 and y>=0 and y not in deg[1-s]:
                    # urgent: small new number y; small half-finished x; opening an old leaf is allowed but not wanted
                    c=y+(x if d==2 else max(x,.5*z)+.02*z)+noise*rnd.random()
                    if best is None or c<best[0]: best=(c,s,x,y)
        if best is None: return z,None
        _,s,x,y=best;deg[s][x]+=1;deg[1-s][y]=1
    done=[]
    for s in(0,1):
        h=0
        while deg[s].get(h) in(1,3): h+=1
        done.append(h)
    return Z,(done,[max(d) for d in deg],[sum(1 for x in range(min(done)) if deg[s].get(x)==1) for s in(0,1)])
for noise in(0,1,5):
    for Z in(100,400,1200): print('front with 1 or 3 neighbours, noise',noise,'places',Z,':',[front(Z,q,noise) for q in range(3)])
# 5. confinement: for every graceful labelling, sum (p+q-N)^2 <= (leaves) N^2/2 - N(N-1)/2 (inner nodes only lower it)
def zig(n): N=n-1;return [i//2 if i%2==0 else N-i//2 for i in range(n)]
for n in(10,101,1000):
    f=zig(n);N=n-1;print('zigzag path',n,'sum of squared offsets',sum((f[i]+f[i+1]-N)**2 for i in range(n-1)),'bound',N*(N+1)//2)
