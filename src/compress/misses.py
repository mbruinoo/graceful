"""Trees that the bred rule misses under every one of R random orders of ties. python3 misses.py TREES n R [no-exception]"""
import sys,random,networkx as nx
from collections import Counter
from multiprocessing import Pool
R=int(sys.argv[3]); simple=len(sys.argv)>4
def info(G,s):
    d=nx.single_source_shortest_path_length(G,s); below={}
    for v in sorted(d,key=d.get,reverse=True): below[v]=1+sum(below[w] for w in G[v] if d[w]>d[v])
    return below
def run(G,s,below,r):
    n=len(G); N=n-1; x={s:0}; free=set(range(1,n)); left=set(range(1,n))
    while free:
        top=max(left); m=-9; B=[]
        for p in x:
            for v in G[p]:
                if v in x: continue
                b=below[v]/n; lf=len(G[v])==1
                for y in free:
                    l=abs(y-x[p])
                    if l not in left: continue
                    t=l==top; q=round(l/N+t-b+(0 if simple else b*((y>x[p])+(lf and t))),7)
                    if q>m: m=q; B=[(v,y,l)]
                    elif q==m: B.append((v,y,l))
        if not B: return None
        v,y,l=r.choice(B); x[v]=y; free.discard(y); left.discard(l)
    return x
def cnt(line):
    t=[int(a) for a in line.split()]; G=nx.Graph(list(zip(t[1::2],t[2::2]))); r=random.Random(line); I={s:info(G,s) for s in G}; k=0
    for i in range(R):
        if any(run(G,s,I[s],r) for s in G): k=1; break
    return k
def code(G,v,p): return '('+''.join(sorted(code(G,w,v) for w in G[v] if w!=p))+')'
def feat(line):
    t=[int(a) for a in line.split()]; G=nx.Graph(list(zip(t[1::2],t[2::2]))); eq=0
    for v in G:
        c=Counter(code(G,w,v) for w in G[v]); eq=max([eq]+[k for z,k in c.items() if z!='()'])
    return dict(equal_branches=eq,longest_path_nodes=nx.diameter(G)+1,leaves=sum(d==1 for _,d in G.degree),max_neighbours=max(d for _,d in G.degree),branch_nodes=sum(d>2 for _,d in G.degree)),G
if __name__=="__main__":
    n=sys.argv[2]; L=[l for l in open(sys.argv[1]) if l.startswith(n+' ')]
    with Pool(4) as P: ok=P.map(cnt,L,8)
    M=[l for l,k in zip(L,ok) if not k]; print(n,'nodes: missed',len(M),'of',len(L),'with',R,'orders of ties per start')
    A=[feat(l)[0] for l in L]; B=[feat(l) for l in M]
    if M:
        for f in A[0]: print('  %-20s missed %s | all %s'%(f,sorted(Counter(b[0][f] for b in B).items()),sorted(Counter(a[f] for a in A).items())))
        for b,G in B[:14]: c=nx.center(G)[0]; print('   ',b['equal_branches'],code(G,c,-1))
