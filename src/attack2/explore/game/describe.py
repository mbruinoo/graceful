# Describe tree shapes printed by shapecount (AHU strings) in words. Usage: ./shapecount n 8 | python3 describe.py
import sys, networkx as nx
def parse(s):
    G=nx.Graph(); cnt=[0]
    def rec(i,parent):
        v=cnt[0]; cnt[0]+=1; G.add_node(v)
        if parent is not None: G.add_edge(v,parent)
        i+=1
        while s[i]=='(':
            i=rec(i,v)
        return i+1
    if '|' in s:
        a,b=s.split('|'); rec(0,None); r1=0; st=cnt[0]
        s2=b; 
        # second half rooted at new node joined to root of first
        def rec2(t,i,parent):
            v=cnt[0]; cnt[0]+=1; G.add_node(v)
            if parent is not None: G.add_edge(v,parent)
            i+=1
            while t[i]=='(':
                i=rec2(t,i,v)
            return i+1
        # first half
        G.clear(); cnt[0]=0; rec2(a,0,None); rec2(b,0,0)
    else: rec(0,None)
    return G
def desc(G):
    n=G.number_of_nodes(); deg=sorted((d for _,d in G.degree()),reverse=True)
    leaves=sum(1 for d in deg if d==1); diam=nx.diameter(G)
    spine=G.subgraph([v for v in G if G.degree(v)>1])
    kind=[]
    if deg[0]==n-1: kind.append("star")
    elif diam==n-1: kind.append("path")
    else:
        if spine.number_of_nodes()==0 or max((d for _,d in spine.degree()),default=0)<=2: kind.append("caterpillar")
        if sum(1 for d in deg if d>2)==1: kind.append("spider")
    return f"deg={''.join(map(str,[d for d in deg if d>1]))}+{leaves}leaves diam={diam} {' '.join(kind)}"
for line in sys.stdin:
    p=line.split()
    if line.startswith('n='): print(line.rstrip()); continue
    print(f"  {p[0]:>6}  {desc(parse(p[1])):45s} {p[1]}")
