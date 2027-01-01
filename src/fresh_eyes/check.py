"""Checks for notes/fresh_eyes.md.   python3 check.py pairs 30 | stretch | maps 4 | glue 9"""
import sys, random, itertools
from collections import Counter

def graceful(edges, n):
    if sorted(abs(a-b) for a,b in edges) != list(range(1,n)): return False
    p=list(range(n))
    def f(x):
        while p[x]!=x: x=p[x]
        return x
    for a,b in edges:
        if not (0<=a<n and 0<=b<n): return False
        a,b=f(a),f(b)
        if a==b: return False
        p[a]=b
    return True

def exceptional(m,P,Q):
    (a,b),(c,d)=P,Q; L=m-1
    S={P,Q}
    if (0,L) in S: return False
    if len({a,b,c,d})==3 and len({a,b,c,d,0,L})==3: return True      # triangle with {0,m-1}
    return S=={(0,1),(1,L-1)} or S=={(1,L-1),(L-1,L)}

def build(m,P,Q):
    """Lemma 1: a graceful tree on 0..m-1 holding both edges (lower,upper) of different lengths; None if exceptional."""
    L=m-1
    if exceptional(m,P,Q): return None
    if P[1]-P[0]<Q[1]-Q[0]: P,Q=Q,P
    (a,b),(c,d)=P,Q; p=b-a; q=d-c
    if c<a or d>b:
        if not c<a:                                                   # mirror
            e=build(m,(L-b,L-a),(L-d,L-c)); return [(L-y,L-x) for x,y in e]
        def stair(i,low):                                             # lengths L..low, ends at state (i,i+low)
            E=[];x,y=0,L
            for l in range(L,low-1,-1):
                E.append((x,x+l))
                if x<i and l>low: x+=1
            return E
        if d!=a:                                                      # two stars on [c,b], the rest hung outside
            M=b-c; E=[(c,b),P,Q]
            for x in range(1,M):
                if x in (q,M-p): continue
                E.append((c+x,b) if x==p else (c,c+x))
            return E+[(c,y) for y in range(b+1,m)]+[(x,L) for x in range(c)]
        if c>0:                                                       # c-a-b, c>0
            return stair(c-1,p+1)+[P]+[(c,x) for x in range(c+1,c+p)]
        if a>=2:
            return [(0,l) for l in range(1,m) if l not in (1,p,b)]+[(1,b+1),P,(p,p+1)]
        z=m-2-p; E=[(0,l) for l in range(1,m) if l not in (p,p+1)]+[P]
        if z>=p: return E+[(p,2*p+1)]
        E.remove((0,z)); return E+[(z,L),(p-z,p)]
    E=[];x=0;y=L                                                      # nested: one staircase
    for l in range(L,0,-1):
        E.append((x,x+l)); t=a if l>p else c if l>q else c
        if x<t: x+=1
    return E

def pairs(M):
    for m in range(3,M+1):
        allp=[(a,b) for a in range(m) for b in range(a+1,m)]; ex=0
        for P,Q in itertools.combinations(allp,2):
            if P[1]-P[0]==Q[1]-Q[0]: continue
            e=build(m,P,Q)
            if e is None: ex+=1; continue
            assert graceful(e,m) and P in e and Q in e,(m,P,Q,e)
        print("m",m,"all pairs held; exceptional:",ex)

def rnd_graceful(m):
    """a random graceful tree on 0..m-1 by random search"""
    while True:
        e=[(a,a+l) for l in range(1,m) for a in [random.randrange(m-l)]]
        if graceful(e,m): return e
def root(e,n,r):
    adj=[[] for _ in range(n)]
    for a,b in e: adj[a].append(b);adj[b].append(a)
    par={r:None};st=[r]
    for u in st:
        for w in adj[u]:
            if w not in par: par[w]=u;st.append(w)
    return par
def allmaps(h):
    R=range(-h,h+1); out=[]
    def go(r,used,cur):
        if r>h: out.append(dict(zip(R,cur)));return
        for t in R:
            if abs(r-t)<=h and r-t not in used: go(r+1,used|{r-t},cur+[t])
    go(-h,frozenset(),[]); return out
def stretch(trials=3000):
    sizes=Counter()
    for _ in range(trials):
        m=random.randint(2,9);h=random.randint(1,3);k=2*h+1
        par=root(rnd_graceful(m),m,0); M=allmaps(h)
        E=list(rnd_graceful(h+1)) if h else []
        for y,x in par.items():
            if x is None: continue
            pi={r:0 for r in range(-h,h+1)} if x==0 else random.choice(M)
            E+=[(k*x+pi[r],k*y+r) for r in range(-h,h+1)]
        n=k*(m-1)+h+1
        assert graceful(E,n); sizes[n]+=1
    print("stretch:",trials,"random cases graceful, sizes",min(sizes),"to",max(sizes))

def glue(M):
    """Theorem 2, small check: for every tree P with s edges and node v, and a fixed m>s: is there a way to add P's
    other nodes outside a block of m numbers (v on its lowest) with new lengths m..m+s-1?  Same as: alpha with v top of low side."""
    import networkx as nx
    for s in range(1,M):
        yes=tot=zero=0
        for T in nx.nonisomorphic_trees(s+1):
            for v in T:
                tot+=1;m=s+3;ord_=[v]+[w for _,w in nx.bfs_edges(T,v)];pa={w:u for u,w in nx.bfs_edges(T,v)}
                def go(t,lab,lens,nums):
                    if t==len(ord_): return True
                    w=ord_[t]
                    for x in nums:
                        l=abs(x-lab[pa[w]])
                        if l in lens and go(t+1,{**lab,w:x},lens-{l},nums-{x}): return True
                    return False
                A=[i for i in range(s+1) if go(1,{v:0},frozenset(range(m,m+s)),frozenset(range(-i,0))|frozenset(range(m,m+s-i)))]
                B=[i for i in range(s+1) if alpha(T,v,i,s,ord_,pa)]
                assert A==B; yes+=bool(A); 
                if 0 in A: zero+=1; assert T.degree(v)==s
        print("piece with",s,"edges: nodes",tot,"that serve",yes,"keeping v on 0:",zero)
def alpha(T,v,i,s,ord_,pa):
    def go(t,lab,lens,low,high):
        if t==len(ord_): return not low and not high
        w=ord_[t];up=lab[pa[w]]<=i
        for x in (high if up else low):
            l=abs(x-lab[pa[w]])
            if l in lens and go(t+1,{**lab,w:x},lens-{l},low-{x},high-{x}): return True
        return False
    return go(1,{v:i},frozenset(range(1,s+1)),frozenset(range(i)),frozenset(range(i+1,s+1)))
if __name__=="__main__":
    c=sys.argv[1]
    if c=="pairs": pairs(int(sys.argv[2]))
    if c=="stretch": random.seed(1); stretch()
    if c=="maps":
        for h in range(int(sys.argv[2])+1):
            M=allmaps(h); print("h",h,"maps",len(M),"one-to-one",sum(len(set(p.values()))==2*h+1 for p in M))
    if c=="glue": glue(int(sys.argv[2]))
