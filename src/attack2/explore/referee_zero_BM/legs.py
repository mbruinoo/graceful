# 2.6 : D(a,1)+k legs of length 2 at the centre w ; build per REPORT + Theorem P recipe, check from the definition.
# 2.7 : lemma construction check on many R.
import sys, itertools
def graceful(edges, lab):
    n=len(lab)+0
    L=sorted(abs(lab[x]-lab[y]) for x,y in edges)
    return sorted(lab.values())==list(range(len(edges)+1)) and L==list(range(1,len(edges)+1))
def build26(a,k):
    m=a+3
    lab={'w':3,'ca':0,'cb':1,'lb':2}
    edges=[('w','ca'),('w','cb'),('cb','lb')]
    for i in range(a): lab[f'l{i}']=4+i; edges.append(('ca',f'l{i}'))
    assert graceful(edges,lab)
    p=2; W=2*k
    lab2={x:(v if v<p else v+W) for x,v in lab.items()}
    u=lab2['w']
    cells=list(range(p,p+W))
    for i in range(k):
        c1,c2=cells[i],cells[W-1-i]
        # cell at even distance from u joins u
        if (u-c1)%2==0: near,far=c1,c2
        else: near,far=c2,c1
        lab2[f'a{i}']=near; lab2[f'b{i}']=far
        edges+= [('w',f'a{i}'),(f'a{i}',f'b{i}')]
    return edges,lab2
bad=0;cnt=0
for a in range(1,41):
    for k in range(1,16):
        e,l=build26(a,k); cnt+=1
        if not graceful(e,l): bad+=1; print("26 FAIL",a,k)
print("2.6 cases",cnt,"failures",bad)
# worked example a=2,k=1
e,l=build26(2,1); print("example a=2,k=1:",sorted(abs(l[x]-l[y]) for x,y in e), {x:l[x] for x in l})
# 2.7: for random graceful R with p2 at label 1, build the lemma labelling
import random, networkx as nx
def all_graceful(G,limit=200):
    nodes=list(G.nodes); n=len(nodes); m=n-1; res=[]
    root=nodes[0]; order=[root]; par={root:None}
    for u in order:
        for w in G[u]:
            if w not in par: par[w]=u; order.append(w)
    lab={}; 
    def rec(i,usedL,usedD):
        if len(res)>=limit: return
        if i==n: res.append(dict(lab)); return
        v=order[i]
        for x in range(n):
            if usedL>>x&1: continue
            if i==0: L=None
            else:
                L=abs(x-lab[par[v]])
                if usedD>>L&1: continue
            lab[v]=x
            rec(i+1,usedL|1<<x,usedD|(1<<L if L is not None else 0))
            del lab[v]
    rec(0,0,0); return res
cnt=0;bad=0;noR=0
for nR in range(2,10):
    for R in nx.nonisomorphic_trees(nR):
        for p2 in R.nodes:
            labs=[l for l in all_graceful(R,2000) if l[p2]==1]
            # note: only a sample (limit) of labellings; any one with p2 at label 1 suffices for the lemma
            if not labs: noR+=1; continue
            for l in labs[:3]:
                m=nR-1+4   # edges of T plus leg: R edges + p1p2 + v p1 + v x + x y
                lab={('R',x):l[x]+2 for x in R.nodes}
                lab['v']=0; lab['p1']=m; lab['x']=m-1; lab['y']=1
                edges=[(('R',a),('R',b)) for a,b in R.edges]+[('p1',('R',p2)),('v','p1'),('v','x'),('x','y')]
                cnt+=1
                if not graceful(edges,lab): bad+=1; print("27 FAIL",list(R.edges),p2)
print("2.7 constructions",cnt,"failures",bad,"(R,p2) without label-1 labelling skipped",noR)
