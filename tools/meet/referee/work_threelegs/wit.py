"""Second kind of polyhedron: cut points affine in the legs (exact, nothing eliminated, so obviously sound)."""
import itertools,pickle
from multiprocessing import Pool
from core import *
from omega import norm
src=open(os.path.join(os.path.dirname(__file__),'poly.py')).read()
def system(ks,order,bd,tri,cuts):
    """constraints in vars A,B,C,T.. for the sample's parities and sides"""
    g={}; exec(src.replace("    res=[]\n","    return cons,tvars\n",1),g)
    return g['cert_poly'](ks,order,bd,tri,cuts)
grid=None
def holds(c,p): return all(r[0]+r[1]*p[0]+r[2]*p[1]+r[3]*p[2]>=0 for r in c)
D=[d for d in itertools.product((-1,0,1,2),repeat=3) if sum(map(abs,d))<=3]
def one(c,keep=5):
    ks,order,bd,tri,cuts,f=c
    cons,tv=system(ks,order,bd,tri,cuts)
    if not tv: return tuple(t%2 for t in tri),[]
    A0=[t//2 for t in tri]; T0=[p//2 for p in cuts]
    short='/short/' in f
    steps=(0,1,2,4,7,12,20)
    pts=[tuple(A0[i]+((0 if short and i==0 else s[i])) for i in range(3)) for s in itertools.product(steps,repeat=3)]
    pts=[p for p in pts if p[0]<=p[1]<=p[2]]
    found={}
    Ds=[d for d in D if d[0]==0] if short else D
    for ds in itertools.product(Ds,repeat=len(tv)):
        out=[]
        for r in cons:
            k=r[0]; co=list(r[1:4])
            for t,(d,t0) in enumerate(zip(ds,T0)):
                m=r[4+t]
                k+=m*(t0-sum(x*y for x,y in zip(d,A0)))
                for i in range(3): co[i]+=m*d[i]
            out.append((k,*co))
        out=norm(out)
        if out is None: continue
        S=frozenset(i for i,p in enumerate(pts) if holds(out,p))
        if S and S not in found: found[S]=out
    chosen=[]; cov=set()
    while found and len(chosen)<keep:
        S=max(found,key=lambda s:len(s-cov))
        if not S-cov: break
        cov|=S; chosen.append(sorted(found.pop(S)))
    return tuple(t%2 for t in tri),chosen
if __name__=='__main__':
    certs,_=read_certs()
    pickle.dump(Pool(4).map(one,certs,chunksize=8),open('wit.pkl','wb'))
    print('done')
