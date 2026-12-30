"""Two quick pilots (helm, 30 Dec 2026). python3 src/compress/odd_ideas.py N
(1) signed counts of the graceful labellings of each tree: weight = sign(node order) * sign(edge order) [* product of edge directions, up from one colour class].
    Both signs flip together under every automorphism that fixes a node, so the total depends on the tree only, up to one overall sign.
    Without directions the weight is not well defined on trees with a symmetry that swaps the ends of the middle edge (their nonzero "sign" totals mean nothing); with directions it is.
    Turning every number x into N-x multiplies the weight by (-1)^floor(n/2), with directions by (-1)^(floor(n/2)+n-1): so whole sizes are zero.
(2) the tree with the fewest labellings, up to symmetry."""
import sys,networkx as nx
from collections import defaultdict,Counter
from pilot import canon
def sgn(p):
    p=list(p); s=1; r=sorted(range(len(p)),key=p.__getitem__); seen=[0]*len(p)
    for i in range(len(p)):
        c=0
        while not seen[i]: seen[i]=1; i=r[i]; c+=1
        if c and c%2==0: s=-s
    return s
def order(E,n):
    g=[[] for _ in range(n)]
    for a,b in E: g[a].append(b); g[b].append(a)
    def code(v,p): return '('+''.join(sorted(code(w,v) for w in g[v] if w!=p))+')'
    c=min(range(n),key=lambda v:(code(v,-1),v)); out=[]
    def go(v,p,d):
        out.append((v,p,d))
        for w in sorted((w for w in g[v] if w!=p),key=lambda w:code(w,v)): go(w,v,d+1)
    go(c,-1,0); return out,code(c,-1)
def run(n):
    N=n-1; A=defaultdict(int); B=defaultdict(int); C=Counter(); rep={}
    def rec(l,E,comp):
        if l==0:
            o,k=order(E,n); s=sgn([v for v,_,_ in o])*sgn([abs(v-p) for v,p,_ in o[1:]]); d=1
            for v,p,h in o[1:]: d*=1 if (v>p)==(h%2==1) else -1
            A[k]+=s; B[k]+=s*d; C[k]+=1; rep.setdefault(k,E); return
        for a in range(N-l+1):
            x,y=comp[a],comp[a+l]
            if x!=y: rec(l-1,E+[(a,a+l)],[x if c==y else c for c in comp])
    rec(N,[],list(range(n)))
    f=lambda D:'zero on %d of %d; sizes seen %s'%(sum(D[k]==0 for k in C),len(C),sorted(Counter(abs(D[k]) for k in C).items())[:12])
    print(n,'nodes | sign',f(A),'| sign and direction',f(B)); m=sorted(C,key=C.get)
    print('   fewest labellings:',[(C[k],rep[k]) for k in m[:3]],'median',C[m[len(m)//2]],flush=True)
if __name__=="__main__":
    for n in range(4,int(sys.argv[1])+1): run(n)
