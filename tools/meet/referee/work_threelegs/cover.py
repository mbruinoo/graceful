import sys,time,itertools,random
from core import *
from omega import *
from poly import cert_poly
import pickle,os
certs,pts=read_certs()
big={};short={};nin=0;nem=0
from multiprocessing import Pool
def one(c): return cert_poly(*c[:5])
if not os.path.exists('polys.pkl'):
    pickle.dump(Pool(3).map(one,certs,chunksize=4),open('polys.pkl','wb'))
W=pickle.load(open('wit.pkl','rb'))
for (ks,order,bd,tri,cuts,f),(p,L,ie),(_,L2) in zip(certs,pickle.load(open('polys.pkl','rb')),W):
    L=L2+L
    nin+=ie; empty=not L
    if '/short/' in f:
        N=int(f.split('/')[-1].split('-')[0]); assert tri[0]==N
        for cons in L: short.setdefault((N,p),[]).append((cons,ks,order,bd,tri,cuts))
    else:
        for cons in L: big.setdefault(p,[]).append((cons,ks,order,bd,tri,cuts))
    nem+=empty
print('certs',len(certs),'inexact eliminations',nin,'certs with empty shadow (dropped)',nem,flush=True)
def domain(p,amin,afix=None):
    pa,pb,pc=p
    # a=2A+pa etc.
    d=[(pa-amin,2,0,0),(pb-pa,-2,2,0),(pc-pb,0,-2,2)]
    if afix is not None: d=[((afix-pa)//2,-1,0,0),((pa-afix)//2,1,0,0)]+d[1:]
    return d
def points_of(reg,p,limit=60):
    """all integer points of a region, None if more than limit or lengths exceed 400"""
    res=[]
    def rec(cons,v,fixed):
        if v==4: res.append(tuple(2*fixed[i]+p[i] for i in range(3))); return len(res)<=limit
        for val in range(0,201):
            e=[0,0,0,0]; e[v]=1; e[0]=-val
            c2=cons+[tuple(e),tuple(-x for x in e)]
            if sat(c2):
                if not rec(c2,v+1,fixed+[val]): return False
        return True
    # bounded?
    for v in (1,2,3):
        e=[-201,0,0,0]; e[v]=1
        if sat(reg+[tuple(e)]): return None
    return res if rec(reg,1,[]) else None
def run(lists,amin,afix,p):
    polys=[c[0] for c in lists]
    out=uncovered(domain(p,amin,afix),polys)
    pts_=set(); inf=[]
    for reg in out:
        q=points_of(reg,p)
        if q is None: inf.append(reg)
        else: pts_.update(q)
    return pts_,inf
if __name__=='__main__':
    T=time.time(); left=set(); infinite=[]
    for p in itertools.product((0,1),repeat=3):
        q,inf=run(big.get(p,[]),18,None,p); left|=q; infinite+=[('big',p,r) for r in inf]
        print('a>=18',p,len(big.get(p,[])),'points',len(q),'infinite pieces',len(inf),int(time.time()-T),flush=True)
    for a in range(1,18):
        for pb,pc in itertools.product((0,1),repeat=2):
            p=(a%2,pb,pc)
            q,inf=run(short.get((a,p),[]),a,a,p); left|=q; infinite+=[('short',a,p,r) for r in inf]
        print('a =',a,'done; total uncovered points',len(left),'infinite',len(infinite),int(time.time()-T),flush=True)
    import pickle
    pickle.dump((left,infinite),open('uncovered.pkl','wb'))
    print('points',sorted(left))
    for i in infinite[:40]: print('INF',i)
