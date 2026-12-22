# kern.py NMIN NMAX [COUNTS]: all trees whose leaf-bearing nodes carry a number of leaves from COUNTS (default 3,4) and all other nodes none, on NMIN..NMAX nodes; written as nested brackets, outermost = a node of largest degree
import sys,itertools,networkx as nx
sys.path.insert(0,'../pdfind')
from pdlib import canon
lo,hi=int(sys.argv[1]),int(sys.argv[2]);C=[int(a) for a in sys.argv[3].split(',')] if len(sys.argv)>3 else [3,4]
out={}
for k in range(1,hi):
    for S in ([nx.empty_graph(1)] if k==1 else nx.nonisomorphic_trees(k)):
        ends=[u for u in S if S.degree(u)<=1];inner=[u for u in S if S.degree(u)>1]
        if k+min(C)*len(ends)>hi: continue
        for r in range(len(inner)+1):
            if k+min(C)*(len(ends)+r)>hi: break
            for I in itertools.combinations(inner,r):
                H=list(ends)+list(I)
                for c in itertools.product(C,repeat=len(H)):
                    n=k+sum(c)
                    if not lo<=n<=hi: continue
                    E=list(S.edges());z=k
                    for u,a in zip(H,c):
                        for _ in range(a): E.append((u,z));z+=1
                    d={}
                    for a,b in E: d[a]=d.get(a,0)+1;d[b]=d.get(b,0)+1
                    M=max(d.values());out[min(canon(E,v) for v in d if d[v]==M)]=n
for t in sorted(out,key=lambda t:(out[t],t)): print(t)
