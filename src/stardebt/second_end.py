"""Second program for the 29-node break of "Rule S and length 1 or n-1 stays". Shares no code with slicesat.py:
networkx for the cuts, another encoding, another solver (CaDiCaL 1.9.5). python3 second_end.py [S]   (S: plain Rule S)"""
import sys, itertools, multiprocessing as mp, networkx as nx
from pysat.solvers import Solver
from pysat.card import CardEnc, EncType
# centre 0; two stars joined to it, four joined through a node; three leaves each
T=nx.Graph(); kind={}; i=1
for h,m in ((1,2),(2,4)):
    for _ in range(m):
        p=0
        for _ in range(h): T.add_edge(p,i);p=i;i+=1
        kind[p]='direct' if h==1 else 'via'
        for _ in range(3): T.add_edge(p,i);i+=1
n=len(T)
def sequences():                      # one per word in the two kinds: stars of one kind are interchangeable
    out={}
    def go(G,seq,word):
        d=nx.diameter(G)
        if d<=2: out.setdefault(word,seq);return
        ecc=nx.eccentricity(G)
        for c in sorted({next(iter(G[v])) for v in G if ecc[v]==d}):
            L=[w for w in G[c] if G.degree(w)==1];H=G.copy();H.remove_nodes_from(L+[c])
            w=word+(kind.get(c,'centre'),)
            if not any(k[:len(w)]==w for k in out): go(H,seq+[(c,L)],w)
    go(T,[],());return out
def solve(a):
    word,seq,ends=a
    E=list(T.edges());top=[0];cl=[]
    def new(): top[0]+=1;return top[0]
    def card(f,lits,k):
        c=f(lits=lits,bound=k,top_id=top[0],encoding=EncType.seqcounter);top[0]=max(top[0],c.nv);cl.extend(c.clauses)
    x={(v,a):new() for v in T for a in range(n)}
    for v in T: card(CardEnc.equals,[x[v,a] for a in range(n)],1)
    for a in range(n): card(CardEnc.equals,[x[v,a] for v in T],1)
    y={(e,d):new() for e in E for d in range(1,n)}
    for u,v in E:                      # p: the edge sits on the two numbers (a,b)
        ps=[]
        for a in range(n):
            for b in range(n):
                if a!=b:
                    p=new();ps.append(p)
                    cl.extend([[-p,x[u,a]],[-p,x[v,b]],[-p,y[(u,v),abs(a-b)]],[p,-x[u,a],-x[v,b]]])
        cl.append(ps)
        for d in range(1,n):           # redundant: an edge of length d with one end on a has the other on a-d or a+d
            for a in range(n):
                for q,r in ((u,v),(v,u)):
                    cl.append([-y[(u,v),d],-x[q,a]]+[x[r,b] for b in (a-d,a+d) if 0<=b<n])
        card(CardEnc.equals,[y[(u,v),d] for d in range(1,n)],1)
    for d in range(1,n): card(CardEnc.equals,[y[e,d] for e in E],1)
    for v in T:                        # symmetry: the leaves of one star are interchangeable, so take them in rising order
        lv=sorted(w for w in T[v] if T.degree(w)==1)
        for w,z in zip(lv,lv[1:]): cl.extend([-x[w,a],-x[z,b]] for a in range(n) for b in range(a+1))
    cl.extend([-x[0,a]] for a in range((n+1)//2,n))   # a -> n-1-a: the centre may take the lower half
    left=set(T)
    for c,L in seq:
        for w,z in itertools.combinations(L,2):   # distinct numbers pairwise less than |L| apart: consecutive
            cl.extend([-x[w,a],-x[z,b]] for a in range(n) for b in range(n) if abs(a-b)>=len(L))
        left-=set(L)|{c}
        rest=[(u,v) for u,v in E if u in left and v in left]
        if not rest: continue
        z={d:new() for d in range(1,n)};starts=[]
        for d in range(1,n):
            cl.extend([-y[e,d],z[d]] for e in rest);cl.append([-z[d]]+[y[e,d] for e in rest])
            s=new();starts.append(s);cl.append([-z[d],s] if d==1 else [-z[d],z[d-1],s])
        card(CardEnc.atmost,starts,2)
        if ends: cl.append([z[1],z[n-1]])
    with Solver(name='cadical195',bootstrap_with=cl) as S: return word,S.solve()
if __name__=="__main__":
    ends=sys.argv[1:]!=['S'];seqs=sequences()
    print(n,'nodes,',len(seqs),'cutting words',flush=True)
    with mp.Pool(4) as p:
        for word,r in p.imap_unordered(solve,[(w,s,ends) for w,s in seqs.items()]):
            print(''.join(k[0] for k in word),'YES' if r else 'NO',flush=True)
            if r and not ends: break
