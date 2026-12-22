# hubatt.py COUNT NMIN NMAX SEED: random trees for HUB3: a random skeleton whose nodes get 0, 1, 2, 3 or 4 extra leaves, with at least three nodes of 3 or 4 leaves; one per line, outermost = random node of largest degree
import sys,random,networkx as nx
c,lo,hi,seed=map(int,sys.argv[1:]);R=random.Random(seed);out=set()
def br(G,v,p): return '('+''.join(sorted(br(G,u,v) for u in G[v] if u!=p))+')'
while len(out)<c:
    k=R.randint(4,10);G=nx.Graph();G.add_node(0)
    for i in range(1,k): G.add_edge(i,R.choice([i-1,R.randrange(i),R.randrange(i)]))
    n=k;big=0
    for u in range(k):
        j=R.choice([0,1,2,3,3,4,3]);big+=j>=3
        for _ in range(j): G.add_edge(u,n);n+=1
    if big<3 or not lo<=n<=hi: continue
    v=max(G,key=lambda u:(G.degree(u),R.random()));out.add(br(G,v,-1))
for t in sorted(out): print(t)
