"""Referee A's own checks of src/gracious/MOD8.md (written before reading check_path8.py)."""
import itertools, random, sys
from collections import Counter

# ---- definition ----
def colouring(adj):
    col={0:0};st=[0]
    while st:
        a=st.pop()
        for b in adj[a]:
            if b not in col: col[b]=1-col[a];st.append(b)
    return col
def edges(adj): return [(a,b) for a in adj for b in adj[a] if a<b]
def gracious(adj,f,top,k):
    col=colouring(adj);E=edges(adj);m=len(E)
    if Counter(f[v]%k for v in adj)!=Counter(i%k for i in range(m+1)):return False
    L=Counter(((f[a]-f[b]) if col[a]==top else (f[b]-f[a]))%k for a,b in E)
    return L==Counter(i%k for i in range(1,m+1))
def add(G,a,b):return tuple((x+y)%n for x,y,n in zip(a,b,G))
def cordial(adj,f,G):
    els=list(itertools.product(*map(range,G)))
    V=Counter(f.values());E=Counter(add(G,f[a],f[b]) for a,b in edges(adj))
    return all(max(C[e] for e in els)-min(C[e] for e in els)<=1 for C in (V,E))

def subdivide(adj,u,v,t):
    n=len(adj);new={a:set(adj[a]) for a in adj}
    new[u].remove(v);new[v].remove(u);prev=u
    for i in range(t):
        w=n+i;new[w]={prev};new[prev].add(w);prev=w
    new[prev].add(v);new[v].add(prev);return new

def dcycle(k):
    s=[]
    for i in range(k): s+= [i%k,(-i)%k]
    return s          # positions 0,2,4..=tops
def place(cyc,x,parity):
    """rotate the cycle to start at x (at a position of the given parity, None=any); new nodes c2..c_2k,c1"""
    for p in range(len(cyc)):
        if cyc[p]==x and (parity is None or p%2==parity):
            r=cyc[p:]+cyc[:p];return r[1:]+r[:1]
    raise ValueError

def trees(n):  # random labelled trees + path + star
    yield {i:{j for j in (i-1,i+1) if 0<=j<n} for i in range(n)}
    yield {0:set(range(1,n)),**{i:{0} for i in range(1,n)}}
    for s in range(6):
        r=random.Random(100*n+s);adj={0:set()}
        for i in range(1,n):
            p=r.randrange(i);adj[i]={p};adj[p].add(i)
        yield adj

def labellings(adj,k,top,limit):
    n=len(adj);col=colouring(adj);need=Counter(i%k for i in range(n));lneed=Counter(i%k for i in range(1,n))
    order=[0];par={0:None}
    for a in order:
        for b in adj[a]:
            if b not in par:par[b]=a;order.append(b)
    f={};out=[]
    def go(i):
        if len(out)>=limit:return
        if i==n:out.append(dict(f));return
        v=order[i];p=par[v]
        for q in random.sample(range(k),k):
            if not need[q]:continue
            if p is not None:
                d=((q-f[p]) if col[v]==top else (f[p]-q))%k
                if not lneed[d]:continue
                lneed[d]-=1
            need[q]-=1;f[v]=q;go(i+1);need[q]+=1;del f[v]
            if p is not None:lneed[d]+=1
    go(0);return out

def test_lemma():
    random.seed(1);tot=0;bad=0;ctl=0;ctlrej=0;none=0
    for k in range(1,21):
        C=dcycle(k)
        for n in range(2,10):
            for adj in trees(n):
                for top in (0,1):
                    Ls=labellings(adj,k,top,3)
                    if not Ls:none+=1
                    for f in Ls:
                        col=colouring(adj)
                        for u,v in edges(adj):
                            for a,b in ((u,v),(v,u)):
                                new=subdivide(adj,a,b,2*k)
                                lab=place(C,f[a],0 if col[a]==top else 1)
                                g=dict(f);g.update({n+i:lab[i] for i in range(2*k)})
                                # node 0 keeps its colour (0 is never a new node)
                                tot+=1;bad+=not gracious(new,g,top,k)
                                if k>1:
                                    h=dict(g);h[n]=(h[n]+1)%k;ctl+=1;ctlrej+=not gracious(new,h,top,k)
    print("diff: insertions",tot,"failures",bad,"; controls",ctl,"rejected",ctlrej,"; (tree,k,top) with no labelling",none)
    # all pairs (x,y,colour) for k<=200, on the single edge tail
    bad=0
    for k in range(1,201):
        C=dcycle(k)
        for x in range(k):
            for par in (0,1):
                lab=place(C,x,par); path=[x]+lab
                if sorted(lab)!=sorted(list(range(k))*2) or lab[-1]!=x:bad+=1
                if x<3 or k<60:
                    d=Counter(((path[j]-path[j+1]) if (par+j)%2==0 else (path[j+1]-path[j]))%k for j in range(2*k))
                    bad+= d!=Counter(list(range(k))*2)
    print("diff k<=200 failures",bad)

def test_sums():
    bad=tot=0
    for k in range(1,101):
        C=[(i//2,) for i in range(2*k)]
        for x in range(k):
            lab=place(C,(x,),None);path=[(x,)]+lab;tot+=1
            d=Counter(add((k,),path[j],path[j+1]) for j in range(2*k))
            bad+= not(d==Counter({(i,):2 for i in range(k)}) and Counter(lab)==d and lab[-1]==(x,))
    print("sums Z_k",tot,"failures",bad)
    # whole trees through the balance definition
    random.seed(2);tot=bad=0
    for k in range(2,9):
        G=(k,);C=[(i//2,) for i in range(2*k)]
        for n in range(2,8):
            for adj in trees(n):
                f=None
                for _ in range(4000):
                    g={v:(random.randrange(k),) for v in adj}
                    if cordial(adj,g,G):f=g;break
                if not f:continue
                for u,v in edges(adj):
                    lab=place(C,f[u],None);g=dict(f);g.update({n+i:lab[i] for i in range(2*k)})
                    tot+=1;bad+=not cordial(subdivide(adj,u,v,2*k),g,G)
    print("sums whole trees",tot,"failures",bad)

def seq(G,x,y,t,diff,xtop=True,budget=10**7):
    """exhaustive: insert t nodes into edge x-y; node labels add each element t/|G| times,
    the t+1 new edges = old edge label + each element t/|G| times. Old nodes fixed."""
    els=list(itertools.product(*map(range,G)));k=len(els);mu=t//k
    neg=lambda a:tuple((-p)%n for p,n in zip(a,G))
    def lab(a,b,j):   # edge from path position j (label a) to j+1 (label b)
        if not diff:return add(G,a,b)
        top_a = xtop==(j%2==0)
        return add(G,a,neg(b)) if top_a else add(G,b,neg(a))
    need=Counter({e:mu for e in els});le=Counter({e:mu for e in els});le[lab(x,y,0)]+=1
    path=[x]
    def go(j):
        if j==t:return le[lab(path[-1],y,t)]>0
        for q in els:
            if need[q]:
                d=lab(path[-1],q,j)
                if le[d]:
                    need[q]-=1;le[d]-=1;path.append(q)
                    if go(j+1):return True
                    path.pop();need[q]+=1;le[d]+=1
        return False
    return go(0)

KS=range(2,10)
def test_short():
    for k in KS:
        G=(k,);r=Counter();t=0
        for x in range(k):
            for y in range(k):
                for xt in (True,False):
                    ok=seq(G,(x,),(y,),k,True,xt);r[(x==y,ok)]+=1
        print("diff k=%d, k nodes: (x==y,possible)->count"%k,dict(r))
    for name,G in (("Z8",(8,)),("Z2xZ4",(2,4)),("Z2^3",(2,2,2))):
        els=list(itertools.product(*map(range,G)));r=Counter()
        for x in els:
            for y in els:r[(x==y,seq(G,x,y,8,False))]+=1
        print("sums",name,"8 nodes: (x==y,possible)->count",dict(r))
        r=Counter()
        for x in els:
            for y in els:r[seq(G,x,y,16,False)]+=1
        print("sums",name,"16 nodes all pairs",dict(r))

for a in sys.argv[1:]:
    if a=="test_sumshort": KS=()
    globals()["test_short" if a=="test_sumshort" else a]()
