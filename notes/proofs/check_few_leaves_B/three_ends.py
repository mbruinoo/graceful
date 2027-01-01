import sys,networkx as nx
from ortools.sat.python import cp_model
def alpha(G,tl=40,extra=None,sym=None):
    col=nx.bipartite.color(G);N=G.number_of_edges()
    A=[v for v in G if col[v]==0];B=[v for v in G if col[v]==1]
    for X,Y in((A,B),):
        m=cp_model.CpModel();z={v:m.NewIntVar(0,len(X)-1,'') for v in X};z.update({v:m.NewIntVar(0,len(Y)-1,'') for v in Y})
        m.AddAllDifferent([z[v] for v in X]);m.AddAllDifferent([z[v] for v in Y])
        s=[]
        for u,v in G.edges():
            t=m.NewIntVar(0,N-1,'');m.Add(t==z[u]+z[v]);s.append(t)
        m.AddAllDifferent(s)
        for v in G:
            L=sorted([u for u in G[v] if G.degree(u)==1],key=str)
            for a,b in zip(L,L[1:]):m.Add(z[a]<z[b])
        if extra:extra(m,z)
        S=cp_model.CpSolver();S.parameters.num_workers=2;S.parameters.max_time_in_seconds=tl
        r=S.Solve(m)
        if r in(cp_model.OPTIMAL,cp_model.FEASIBLE):return {v:S.Value(z[v]) for v in G},col
        return S.StatusName(r),None
def tree(cs,leg,cu=0):
    G=nx.Graph()
    for i,c in enumerate(cs):
        G.add_edge('u',f'v{i}')
        for j in range(c):G.add_edge(f'v{i}',f'v{i}l{j:02}')
    p='u'
    for j in range(leg):G.add_edge(p,f'p{j:02}');p=f'p{j:02}'
    for j in range(cu):G.add_edge('u',f'ul{j:02}')
    return G
if __name__=='__main__':
    for cs in [(2,2,2),(3,3,3),(5,5,5),(8,8,8),(5,5),(8,8)]:
        for leg in (1,2,3,4,5,6,7,8,10,12):
            r,c=alpha(tree(cs,leg),12)
            print(cs,leg,r if c is None else {v:r[v] for v in r if 'l' not in v},flush=True)
