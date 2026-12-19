"""Emit parent arrays (BFS from vertex 0) for all trees on n dots, or the double-star family. python3 gen.py all N | gen.py ds A B L"""
import sys, networkx as nx
def emit(adj, n, root=0):
    order=[root]; idx={root:0}; par=[]
    for v in order:
        for w in adj[v]:
            if w not in idx: idx[w]=len(order); order.append(w); par.append(idx[v])
    print(n, *par)
if sys.argv[1]=="all":
    n=int(sys.argv[2])
    for T in nx.nonisomorphic_trees(n):
        emit({v:list(T[v]) for v in T}, n)
else:
    for A in range(1,int(sys.argv[2])+1):
        for B in range(A,int(sys.argv[3])+1):
            for L in range(0,int(sys.argv[4])+1):
                adj={}; 
                def e(a,b): adj.setdefault(a,[]).append(b); adj.setdefault(b,[]).append(a)
                e('w','c1'); e('w','c2')
                for i in range(A): e('c1',('a',i))
                for i in range(B): e('c2',('b',i))
                prev='w'
                for i in range(L): e(prev,('p',i)); prev=('p',i)
                emit(adj, len(adj), 'w'); 
