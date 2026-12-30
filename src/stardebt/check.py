"""Second program, written from the definitions with networkx: python3 check.py n. Compare with ./chain n and hit.py."""
import sys, itertools, networkx as nx
n=int(sys.argv[1])
def runs(s): s=set(s); return sum(x-1 not in s for x in s)
def slices(G):
    d=nx.diameter(G)
    if d<=2: return None
    ecc=nx.eccentricity(G); out=set()
    for v in G:
        if ecc[v]==d: out.add(next(iter(G[v])))
    return out
RULE={'leaves':lambda n,R,L:runs(L)==1,'len2':lambda n,R,L:runs(abs(a-b) for a,b in R.edges)<=2,'num2':lambda n,R,L:runs(R)<=2,
 'num1':lambda n,R,L:runs(R)==1,'len1':lambda n,R,L:runs(abs(a-b) for a,b in R.edges)==1}
SETS=[('num1',),('leaves',),('len2',),('leaves','len2'),('num2',),('num2','leaves'),('len1',),('num2','len1')]
def ok(G,rs):
    cs=slices(G)
    if cs is None: return True
    for c in cs:
        L=[w for w in G[c] if G.degree(w)==1]
        R=G.copy(); R.remove_nodes_from(L+[c])
        if all(RULE[r](n,R,L) for r in rs) and ok(R,rs): return True
    return False
from collections import defaultdict
debts=defaultdict(lambda:defaultdict(set)); bad={s:0 for s in SETS}
def marked(R,p,v=None):
    def f(x,q): return '('+('*' if x==p else '')+''.join(sorted(f(w,x) for w in R[x] if w!=q))+')'
    return f(p if v is None else v,None)
pin=defaultdict(lambda:defaultdict(set))
for T in nx.nonisomorphic_trees(n):
    order=list(nx.bfs_tree(T,max(T,key=T.degree))); par={}
    for i,v in enumerate(order): par[v]=next((w for w in T[v] if w in order[:i]),None)
    labs=[]
    def go(i,f,E):
        if i==n: labs.append(dict(f)); return
        v=order[i]
        for x in range(n):
            if x in f.values(): continue
            if par[v] is not None:
                l=abs(x-f[par[v]])
                if l in E: continue
            else: l=None
            f[v]=x; go(i+1,f,E|({l} if l else set())); del f[v]
    go(0,{},frozenset())
    todo=set(SETS)
    for f in labs:
        G=nx.relabel_nodes(T,f)
        for s in list(todo):
            if ok(G,s): todo.discard(s)
        for c in slices(G) or ():
            L=[w for w in G[c] if G.degree(w)==1]; a=next(w for w in G[c] if w not in L)
            R=G.copy(); R.remove_nodes_from(L+[c]); D=(tuple(sorted(L+[c])),c,a)
            debts[len(L)][D].add(marked(R,a))
            if 0 in R: pin[len(L)][D].add(marked(R,a,0))
    for s in todo:
        bad[s]+=1
        if s==('num1',) and n==7: print('7-node tree with no block-only slicing, degrees',sorted(d for _,d in T.degree),'diameter',nx.diameter(T))
print(n,'trees with no good whole slicing:',bad)
def cover(D):
    U=set().union(*D.values()); sets=list({frozenset(s) for s in D.values()})
    import numpy as np; from scipy.optimize import milp,LinearConstraint,Bounds
    A=np.array([[u in s for s in sets] for u in U],float)
    return len(U),round(milp(np.ones(len(sets)),constraints=LinearConstraint(A,1,np.inf),integrality=1,bounds=Bounds(0,1)).fun)
print(n,'joint only  (rests, least cover) by k:',{k:cover(D) for k,D in sorted(debts.items())})
print(n,'one node on 0 too:',{k:cover(D) for k,D in sorted(pin.items())})
