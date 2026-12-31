import networkx as nx, sys
from lib import *
S_=S();cnt=0;bad=[]
Y=endtree(0,0,0,3,0); Yg=nx.Graph(Y[1])
for n in range(4,15):
    m=0
    for G in nx.nonisomorphic_trees(n):
        m+=1
        if n==7 and nx.is_isomorphic(G,Yg): continue
        cnt+=1
        ok,b,f=S_.solve(n,list(G.edges()),c34(n))
        if not ok: bad.append((n,list(G.edges()),b))
    print(n,m,len(bad),flush=True)
print("checked",cnt,"fail",bad)
# control: Y cannot reach 6 bipartitely; does at 5
print("Y control",S_.solve(7,Y[1],6)[:2],S_.solve(7,Y[1],5)[:2])
