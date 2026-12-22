"""Lemma 4 (wide node) and the count of trees with no line.  usage: wide.py DIR  (DIR has all_N.txt, d3_N.txt from slotsets)"""
import sys,math
from solve import parse,solve
import networkx as nx
D=sys.argv[1]
def tree(s):
    P=parse(s);T=nx.Graph();T.add_nodes_from(range(len(P)));T.add_edges_from((i,p) for i,p in enumerate(P) if p>=0);return T
def key(T):
    def h(v,p): return "("+"".join(sorted(h(c,v) for c in T[v] if c!=p))+")"
    return max(h(v,-1) for v in nx.center(T))
def viol(T):
    """largest excess of h over the bound over all nodes c; also whether k=0,h>2 somewhere"""
    col=nx.bipartite.color(T);n=len(T);best=-9
    for c in T:
        f=sum(col[v]==col[c] for v in T);k=n-f-T.degree(c);h=sum(T.degree(v)>1 for v in T[c])
        best=max(best,h-2-k-math.sqrt(2*k*(f-1)))
    return best
for n in range(5,15):
    seen={}
    for l in open(f"{D}/all_{n}.txt"):
        s,f,x,b=l.split()
        if s.count("(")==n:
            T=tree(s);k=key(T)
            if k not in seen: seen[k]=(T,x!="0")
    no=[T for T,ok in seen.values() if not ok]; wrong=sum(ok and viol(T)>1e-9 for T,ok in seen.values())
    d4=[(ok,all(sum(T.degree(u)>1 for u in T[v])<=2 for v in T)) for T,ok in seen.values() if nx.diameter(T)==4]
    print(n,"trees",len(seen),"no line",len(no),"of max degree 3:",sum(max(d for _,d in T.degree())==3 for T in no),"| forbidden by Lemma 4",sum(viol(T)>1e-9 for T in no),
      "Lemma 4 wrong",wrong,"| diameter 4:",len(d4),"line but not caterpillar or the reverse",sum(a!=b for a,b in d4),flush=True)
for n in (15,16):
    ks=set()
    for l in open(f"{D}/d3_{n}.txt"):
        s,f,x,b=l.split()
        if x=="0": ks.add(key(tree(s)))
    print(n,"max degree 3, trees with no line",len(ks))
for p in range(2,6):
    s="("+"(())"*p+"((()))"+")";f=p+2
    print("legs of 2:",p,"and a leg of 3; slots of the centre",[t for t in range((f+1)//2) if solve(parse(s),t,60,4)[0]!="no"],"excess over the bound",round(p+1-3-math.sqrt(2*(p+1)),2))
