# Referee's checker: build the labelled tree as an edge list, test the definition only.
import sys, numpy as np
L=open(sys.argv[1]).read().split('\n'); n,m,u,v,al,be=map(int,L[0].split())
isq,lab,ce,own=[np.array(l.split(),dtype=np.int64) for l in L[1:5]]; ce=ce.reshape(-1,2)
# wanted tree: core edges, two leaves at each cherry, al at u, be at v. Node ids: core 0..m-1, then leaves.
want=np.zeros(m,int); want+=2*isq; want[u]+=al; want[v]+=be
leafno=np.where(~((own>=0)&(own<m)))[0]; o=own[leafno]
par=np.where(o==-1,u,np.where(o==-2,v,o-m)); assert (o!=-9).all() and par.min()>=0
got=np.bincount(par,minlength=m)
num=np.concatenate([lab,leafno]); E=np.concatenate([ce,np.stack([m+np.arange(len(par)),par],1)])
root=np.arange(n)
def f(a):
    while root[a]!=a: root[a]=root[root[a]]; a=root[a]
    return a
acyc=True
for a,b in ce.tolist():
    a,b=f(a),f(b); acyc&=a!=b; root[a]=b
d=np.sort(np.abs(num[E[:,0]]-num[E[:,1]]))
ok=dict(nodes=len(num)==n,edges=len(E)==n-1,core_is_tree=acyc and len(ce)==m-1,leaf_counts=(got==want).all(),
 numbers=(np.sort(num)==np.arange(n)).all(),lengths=(d==np.arange(1,n)).all())
print('own checker:',{k:bool(x) for k,x in ok.items()})
bad=num.copy(); bad[[5,6]]=bad[[6,5]]; d=np.sort(np.abs(bad[E[:,0]]-bad[E[:,1]])); print('  control, two numbers swapped, lengths ok:',bool((d==np.arange(1,n)).all()))
