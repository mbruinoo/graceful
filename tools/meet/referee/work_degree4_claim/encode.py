"""python3 -I encode.py LISTPREFIX N : trees of the words (rows.py) against the lobster lists of 'whole N c LISTPREFIX', and against all trees (networkx) for n <= 13."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rows import tree, CARRY
from canon import canon
P,N=sys.argv[1],int(sys.argv[2]); W={n:set() for n in range(2,N+1)}; wt={c:1+sum(k+1 for k in h) for c,h in CARRY.items()}; cnt=0
def go(w,n):
    global cnt
    if w: cnt+=1; m,E,_=tree(w,True); W[n].add(canon(m,E))
    for c in wt:
        if n+wt[c]<=N: go(w+c,n+wt[c])
go("",1)
for n in range(2,N+1):
    L=set(open(P+str(n)).read().split()); s="%d: %d lobsters, from words %d, %s"%(n,len(L),len(W[n]),"same" if L==W[n] else "DIFFERENT")
    if 3<=n<=13:
        import networkx as nx
        k=0
        for g in nx.nonisomorphic_trees(n):
            if max(dict(g.degree).values())<=4:
                h=g.copy()
                for _ in range(2): h.remove_nodes_from([v for v in list(h) if h.degree(v)<=1])
                k+=all(x<=2 for _,x in h.degree)
        s+=", among all trees %d"%k
    print(s,flush=True)
print("words",cnt)
