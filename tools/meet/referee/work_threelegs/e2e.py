"""End to end: triples in and at the edges of the polyhedra get a whole labelling, checked from the definition.
Also tests soundness: every polyhedron containing a sampled point must have cut points there."""
import pickle,random,itertools,sys,time
from core import *
from omega import norm
certs,_=read_certs(); P=pickle.load(open('polys.pkl','rb')); W=pickle.load(open('wit.pkl','rb'))
def holds(c,p): return all(r[0]+sum(x*y for x,y in zip(r[1:],p))>=0 for r in c)
rows=[]
for (ks,order,bd,tri,cuts,f),(p,L,_),(_,L2) in zip(certs,P,W):
    rows.append((p,L+L2,ks,order,tuple(bd.index(i) for i in range(len(bd))),tuple(c%2 for c in cuts),f))
def search(t,ks,order,bd,cp):
    ch=[]; it=iter(cp)
    for j in range(3):
        if ks[j]==1: ch.append([(t[j],)])
        else:
            q=next(it); ch.append([(x,t[j]-x) for x in range(q or 2,t[j],2)])
    for s in itertools.product(*ch):
        lens={(j,i):s[j][i] for j in range(3) for i in range(ks[j])}
        x,_,_=solve(ks,order,bd,{k:K(v) for k,v in lens.items()})
        if all(0<=x[k][0]<=(m-1)//2 and not(x[k][0]>=1 and m==4*x[k][0]+1) for k,m in lens.items()):
            r=build(t,ks,order,bd,lens); assert r; return r
rng=random.Random(int(sys.argv[2]) if len(sys.argv)>2 else 7)
def sample():
    a=rng.choice([rng.randint(1,17),18,19,rng.randint(18,60),rng.randint(18,120)])
    b=a+rng.choice([0,1,2,a,rng.randint(0,40),rng.randint(0,150)])
    c=b+rng.choice([0,1,2,a,a+1,rng.randint(0,40),rng.randint(0,200)])
    return (a,b,c)
T=time.time(); done=0; unsound=0; nob=0; big=0
while time.time()-T<float(sys.argv[1]):
    t=sample()
    if t[0]==2 and t[1]==2 or (t[0]==t[2] and t[0]%2==0) or t in TWELVE: continue
    p=tuple(x%2 for x in t); A=[x//2 for x in t]
    cand=[r for r in rows if r[0]==p and ('/short/' not in r[6] or int(r[6].split('/')[-1].split('-')[0])==t[0]) and any(holds(c,A) for c in r[1])]
    if not cand: nob+=1; continue
    for r in rng.sample(cand,min(3,len(cand))):
        if search(t,*r[2:6]) is None: unsound+=1; print('UNSOUND',t,r[2:])
    done+=1; big=max(big,sum(t)+1)
print('triples labelled and checked:',done,'largest',big,'nodes; unsound:',unsound,'; outside all polyhedra (single points):',nob)
