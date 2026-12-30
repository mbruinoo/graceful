"""Bell and Cummins 2019 (Australas. J. Combin. 75, 343-356), Theorem 3.1, re-programmed from the statement.
2k+1 graceful pieces of n edges each, compatible at 0, glued at 0 to a graceful tree with k edges. The pieces get exactly the
lengths k+1 .. k+(2k+1)n, the tree keeps 1 .. k. Checks: random collections, Example 4.5, and the picture's spider.
python3 src/lit/graceful_pairings.py"""
import random,itertools
def pair(i,k): return -(k+i) if i<=0 else 1+k-i
def side(E):                                   # nodes are their numbers; side of 0 is False
    g={}
    for a,b in E: g.setdefault(a,[]).append(b); g.setdefault(b,[]).append(a)
    s={0:False}; st=[0]
    while st:
        v=st.pop()
        for w in g[v]:
            if w not in s: s[w]=not s[v]; st.append(w)
    return s
def data(E):
    """what must agree: side of every number, the lengths at 0, the lengths whose upper-side number is the larger"""
    s=side(E); return tuple(sorted(s.items())),frozenset(max(e) for e in E if 0 in e),frozenset(abs(a-b) for a,b in E if (a>b)==s[a])
def glue(pieces,G):
    k=len(G); m=2*k+1; assert len(pieces)==m
    E=[(('G',a) if a else 0,('G',b) if b else 0) for a,b in G]; f={v:(v[1] if v else 0) for e in E for v in e}; f[0]=0
    for i,P in zip(range(-k,k+1),pieces):
        s=side(P)
        for a,b in P: E.append(((i,a) if a else 0,(i,b) if b else 0))
        for x in s:
            if x: f[i,x]=m*x+(i if s[x] else pair(i,k))
    return E,f
def graceful(E,f): N=len(E); return len(f)==N+1 and sorted(f.values())==list(range(N+1)) and sorted(abs(f[a]-f[b]) for a,b in E)==list(range(1,N+1))
def gracious(E,f):
    up={};
    for a,b in E:
        if f[a]>f[b]: a,b=b,a
        if up.setdefault(a,0)!=0 or up.setdefault(b,1)!=1: return False
    return True
def trees(n):
    """all graceful trees with n edges, as edge lists on 0..n (one edge of every length)"""
    out=[]
    for c in itertools.product(*[range(n-l+1) for l in range(1,n+1)]):
        E=[(a,a+l) for l,a in zip(range(1,n+1),c)]
        s={0}; ch=True
        while ch:
            ch=False
            for a,b in E:
                if (a in s)!=(b in s): s|={a,b}; ch=True
        if len(s)==n+1: out.append(E)
    return out
P2=[(0,2),(2,1)]
if __name__=="__main__":
    r=random.Random(1); T={n:trees(n) for n in range(1,7)}; cnt=g=mixed=0
    cl={}
    for n in (2,3,4,5,6):
        for E in T[n]: cl.setdefault((n,data(E)),[]).append(E)
    keys=list(cl)
    for _ in range(5000):
        k=r.randint(1,5); G=r.choice(T[k]); c=cl[r.choice(keys)]; P=[r.choice(c) for _ in range(2*k+1)]
        E,f=glue(P,G); assert graceful(E,f); cnt+=1; mixed+=len({tuple(p) for p in P})>1
        idf=lambda E:({v:v for e in E for v in e})
        if gracious(G,idf(G)) and all(gracious(p,idf(p)) for p in P): assert gracious(E,f); g+=1
        L=sorted(abs(f[a]-f[b]) for a,b in E if any(isinstance(v,tuple) and v[0]!='G' for v in (a,b))); assert L==list(range(k+1,len(E)+1))
    print(cnt,'random gluings graceful,',mixed,'with different pieces,',g,'gracious where the theorem says so')
    p5=[(0,5),(5,1),(1,4),(4,2),(2,3)]; sp=next(E for E in T[6] if gracious(E,{v:v for v in range(7)}) and sum(0 in e for e in E)==3 and all(sum(v in e for e in E)<=2 for v in range(1,7)) and sorted(sum(v in e for e in E) for v in range(1,7))==[1,1,1,2,2,2])
    E,f=glue([p5]*13,sp); assert graceful(E,f) and gracious(E,f); print('Example 4.5: spider with 13 legs of 5 edges and 3 legs of 2:',len(f),'nodes, gracious')
