"""trees.py: tree generators for referee B (own code). usage: trees.py KIND ARGS ; prints "START edges" lines."""
import sys, random, networkx as nx
class T:
    def __init__(s): s.E=[]; s.n=1
    def leg(s,v,L):
        for _ in range(L): s.E.append((v,s.n)); v=s.n; s.n+=1
        return v
    def out(s,st): print(st,*["%d-%d"%e for e in s.E])
def spider(L):
    t=T(); [t.leg(0,x) for x in L]; return t
k=sys.argv[1]; A=list(map(int,sys.argv[2:]))
if k=="all":                                   # all trees on n nodes, START word from env-like third arg: 0 all, 3 degree>=3
    for g in nx.nonisomorphic_trees(A[0]): print("all" if A[1]==0 else "d3",*["%d-%d"%e for e in g.edges()])
if k=="path":                                  # path on n nodes from every node up to symmetry
    n=A[0]
    for i in range((n+1)//2): print(i,*["%d-%d"%(j,j+1) for j in range(n-1)])
if k=="sp3":                                   # all S(a,b,c) on n nodes, centre
    m=A[0]-1
    for a in range(1,m):
        for b in range(a,m):
            c=m-a-b
            if c>=b: spider([a,b,c]).out(0)
if k=="sp3a":                                  # S(a,b,c) on n nodes with shortest leg a = A[1]
    m=A[0]-1;a=A[1]
    for b in range(a,m):
        c=m-a-b
        if c>=b: spider([a,b,c]).out(0)
if k=="two":                                   # two nodes of degree 3: legs a,b | path L | legs c,d; n nodes, all with min legs <= A[1]
    m=A[0]-1
    for L in range(1,m):
        for a in range(1,m):
            for b in range(a,m-L-a):
                for c in range(1,m-L-a-b):
                    d=m-L-a-b-c
                    if d>=c and min(a,c)<=A[1]:
                        t=T(); h=t.leg(0,L); t.leg(0,a);t.leg(0,b);t.leg(h,c);t.leg(h,d); t.out("d3")
if k=="tworand":
    random.seed(A[2]); 
    for _ in range(A[1]):
        m=A[0]-1; c=sorted(random.sample(range(1,m),4)); p=[c[0]]+[c[i]-c[i-1] for i in (1,2,3)]+[m-c[3]]
        t=T(); h=t.leg(0,p[0]); t.leg(0,p[1]);t.leg(0,p[2]);t.leg(h,p[3]);t.leg(h,p[4]); t.out("d3")
if k=="broom":                                 # path of L edges ending in a hub with s leaves, plus optional leg
    n=A[0]
    for s in range(2,n-2): t=T(); t.leg(0,n-1-s); [t.leg(0,1) for _ in range(s)]; t.out("d3")
if k=="lob":                                   # lobsters with a long spine: N trees on n nodes, s side branches of 1 or 2 edges
    n,N,s,seed=A; random.seed(seed)
    for _ in range(N):
        b=[random.choice([1,2,2]) for _ in range(s)]; L=n-1-sum(b); t=T(); sp=[0]
        for _ in range(L): sp.append(t.leg(sp[-1],1))
        for x in b: t.leg(random.choice(sp[2:-2]),x)
        t.out("d3")
if k=="legs2":                                 # two-leg trees with s spares: path through v with legs a,b plus s leaves on v
    n,s=A
    for a in range(1,(n-1-s)//2+1): spider([a,n-1-s-a]+[1]*s).out(0)
