"""Second program for a bred formula: longest + depth - central. python3 check_bred.py TREES n [shuffles]
Move: numbered node p, free neighbour v, free number y, unused length. Score = (1 if the length is the longest unused) + (steps from start to v)/n - centrality of v, where centrality = (n-1)/(sum of distances). Ties: random."""
import sys,random,networkx as nx
import functools
def sub(G,d,v): return 1+sum(sub(G,d,w) for w in G[v] if d[w]>d[v])
def run(G,start,r):
    n=len(G); dist=nx.single_source_shortest_path_length(G,start); cen=G.graph['c']; x={start:0}; used=set()
    while len(x)<n:
        top=max(l for l in range(1,n) if l not in used); best=[]
        for p in x:
            for v in G[p]:
                if v in x: continue
                for y in set(range(n))-set(x.values()):
                    l=abs(y-x[p])
                    if l in used: continue
                    best.append((round(l/(n-1)+(l==top)+sub(G,dist,v)/n*((y>x[p])+(G.degree(v)==1)*(l==top))-sub(G,dist,v)/n,7),v,y,l))
        if not best: return None
        m=max(best)[0]; _,v,y,l=r.choice([b for b in best if b[0]==m]); x[v]=y; used.add(l)
    assert sorted(x.values())==list(range(n)) and sorted(abs(x[a]-x[b]) for a,b in G.edges)==list(range(1,n)); return x
if __name__=="__main__":
    n=int(sys.argv[2]); r=random.Random(7); L=[l.split() for l in open(sys.argv[1]) if l.startswith(sys.argv[2]+' ')]; k=[0,0]
    for t in L:
        E=[int(a) for a in t[1:]]; G=nx.Graph(list(zip(E[::2],E[1::2]))); G.graph['c']={v:(n-1)/sum(nx.single_source_shortest_path_length(G,v).values()) for v in G}
        a=[any(run(G,s,r) for s in G) for _ in range(int(sys.argv[3]))]; k[0]+=a[0]; k[1]+=any(a)
    print(n,'nodes, random ties: one try per start',k[0],'of',len(L),'| any of',sys.argv[3],'tries',k[1],flush=True)
