"""Least number of edge-disjoint caterpillars covering a tree (exact, linear DP), and checks of min jumps >= that - 1.
python3 cat_cover.py FILE   FILE = jumpsM.txt from ./compress M dump DIR  (min jumps, then left ends longest first)."""
import sys,collections
def cat_cover(adj):
    INF=10**9
    def go(v,p):
        # options of the edge to the parent: 'L' v has no child edge in that piece, 'A' v has <=1 internal child in it, 'B' two
        kids=[go(w,v) for w in adj[v] if w!=p]
        D={(0,0,0):0}            # (number of A kids, number of B kids, has a leaf-type kid) -> cost below
        for k in kids:
            E={}
            for (a,b,l),c in D.items():
                for typ,x in k.items():
                    key=(a+(typ=='A'),b+(typ=='B'),l|(typ=='L'))
                    E[key]=min(E.get(key,INF),c+x)
            D=E
        res={'L':INF,'A':INF,'B':INF}
        for (a,b,l),c in D.items():
            res['L']=min(res['L'],c+b+(a+1)//2+(1 if a==0 and l else 0))
            for t in (0,1,2):
                if t>a or (t==0 and not l): continue
                typ='B' if t==2 else 'A'
                res[typ]=min(res[typ],c+b+(a-t+1)//2)
        return res
    r=go(0,-1)
    # the root has no parent edge: close everything
    return r['L']
def tree_of(a):
    n=len(a)+1; adj=[[] for _ in range(n)]
    for i,x in enumerate(a):
        u,v=x,x+n-1-i; adj[u].append(v); adj[v].append(u)
    return adj
if __name__=="__main__":
    H=collections.Counter()
    for line in open(sys.argv[1]):
        j,*a=map(int,line.split()); c=cat_cover(tree_of(a)); H[(c,j)]+=1
    print('(caterpillars needed, least jumps): trees',sorted(H.items()))
    assert all(j>=c-1 and j!=1 for c,j in H)
