"""What decides how far out a node's number lies? python3 melt_stats.py MELTBINARY TREES  (random recursive trees, 24 nodes), then all labellings of all trees on 10 nodes."""
import sys,subprocess,random,numpy as np,networkx as nx
from collections import defaultdict
from pilot import canon
def feats(G):
    n=len(G); d=dict(nx.all_pairs_shortest_path_length(G)); s=np.array([sum(d[v].values()) for v in range(n)],float)/(n-1)
    deg=np.array([G.degree(v) for v in range(n)],float); nb=np.array([sum(G.degree(w) for w in G[v]) for v in range(n)],float)
    return deg,-s,nb
def rk(x): return np.argsort(np.argsort(np.asarray(x)+1e-9*np.arange(len(x)))).astype(float)
def r2(y,*X):
    A=np.column_stack([np.ones(len(y))]+list(X)); b,*_=np.linalg.lstsq(A,y,rcond=None); return 1-((y-A@b)**2).sum()/((y-y.mean())**2).sum()
def show(name,data):
    m=lambda f:np.mean([f(*z) for z in data])
    print(name,len(data),'trees; share of the spread explained (mean over trees): neighbours %.2f, centrality %.2f, both %.2f; both + neighbours of neighbours %.2f'%(
      m(lambda y,a,b,c:r2(y,a)),m(lambda y,a,b,c:r2(y,b)),m(lambda y,a,b,c:r2(y,a,b)),m(lambda y,a,b,c:r2(y,a,b,c))))
    top=lambda y,k:np.argmax(y)==np.argmax(k)
    print('   the outermost node is: a node with most neighbours in %d, the most central node in %d'%(sum(y[a==a.max()].max()==y.max() for y,a,b,c in data),sum(y[b>b.max()-1e-9].max()==y.max() for y,a,b,c in data)))
    L=[(np.corrcoef(y[a==1],b[a==1])[0,1]) for y,a,b,c in data if (a==1).sum()>3 and b[a==1].std()>0 and y[a==1].std()>0]; print('   among leaves only, correlation with centrality: mean %.2f'%np.mean(L))
    L=[(np.corrcoef(y[a==2],b[a==2])[0,1]) for y,a,b,c in data if (a==2).sum()>3 and b[a==2].std()>0 and y[a==2].std()>0]; L and print('   among nodes with 2 neighbours: mean %.2f'%np.mean(L))
if __name__=="__main__":
    r=random.Random(5); D=[]; S=[]
    for _ in range(int(sys.argv[2])):
        G=nx.Graph([(v,r.randrange(v)) for v in range(1,24)]); o=subprocess.run([sys.argv[1],' '.join('%d-%d'%e for e in G.edges),'600','4000'],capture_output=True,text=True).stdout.splitlines()
        if int(o[0].split()[-1])<60: continue
        t=[l.split() for l in o[1:]]; D.append((np.array([float(x[6]) for x in t]),*feats(G))); S.append((-np.array([float(x[4]) for x in t]),*feats(G)))
    show('OUTWARD, freezing, 24 nodes:',D); show('SETTLES EARLY, freezing, 24 nodes:',S)
    n=10; N=9; acc={}
    def rec(l,E,comp):
        if l==0:
            G=nx.Graph(E); k=canon(E,n)
            if k not in acc: acc[k]=[G,np.zeros(n),0]
            H,y,c=acc[k]; m=next(nx.algorithms.isomorphism.GraphMatcher(H,G).isomorphisms_iter())
            for u,v in m.items(): y[u]+=abs(2*v-N)/N
            acc[k][2]+=1; return
        for a in range(N-l+1):
            x,y=comp[a],comp[a+l]
            if x!=y: rec(l-1,E+[(a,a+l)],[x if c==y else c for c in comp])
    rec(N,[],list(range(n))); X=[]
    for G,y,c in acc.values():
        f=feats(G); y=y/c
        cl=defaultdict(list)
        for v in range(n): cl[canon_at(G,v) if False else tuple(sorted(nx.weisfeiler_lehman_subgraph_hashes(G,iterations=6)[v]))].append(v)
        for q in cl.values(): y[q]=y[q].mean()
        X.append((y,*f))
    X=[x for x in X if x[1].max()<9]; show('OUTWARD, every labelling, 10 nodes:',X)
