# Referee A, LONG_ARMS_7: own check of both certificates from the page's definitions. Variables: block LENGTHS and,
# per cut edge, half the distance between its two points (not the authors' boundary positions).
import json, itertools, random
import numpy as np
from scipy.optimize import linprog
C10=['u','s1','s2','a1','a2','b1','b2']
def load():
    D=json.load(open('../../../../src/lobster/longarms5/c10.json'))
    E=[(('u',0),('s1',0)),(('s1',1),('s2',0)),(('u',0),('a1',0)),(('a1',1),('a2',0)),(('u',0),('b1',0)),(('b1',1),('b2',0))]
    inner=[]
    for cell,i in D['leaves']:
        order,lev,pe,pt=D['types'][i]
        T=dict(order=[C10[j] for j in order],edges=E,lev=lev,pins={C10[j]:(pe[j],pt[j]) for j in range(1,7)},
               groups={'s':['s1','s2'],'a':['a1','a2'],'b':['b1','b2']},id=i)
        assert T['pins']['s2'][0]==0
        inner.append((cell,T))
    D=json.load(open('../../../../src/lobster/longarms7/bottom.json'))
    ends=[]
    for cell,i in D['leaves']:
        cuts,order,lev,pin,E2=D['types'][i]
        pins={b:tuple(v) for b,v in pin.items()}; pins['s0']=(1,1)
        T=dict(order=['s0']+order,edges=[tuple(map(tuple,e)) for e in E2],lev=lev,pins=pins,
               groups={'s':['s0','s2'] if cuts[0] else ['s0'],'a':['a1','a2'] if cuts[1] else ['a'],
                       'b':['b1','b2'] if cuts[2] else ['b']},id=i)
        ends.append((cell,T))
    return inner,ends
def solve(T,share,t=None):
    least=0.06 if T['order'][0]=='s0' else 0
    """share: {'s','a','b'}; t: position of s2's tip (inner). Returns (mu, lengths, points) with largest mu, or None."""
    order,edges,lev,pins=T['order'],T['edges'],T['lev'],T['pins']
    K=len(order); ne=len(edges); assert ne==K-1 and sorted(lev)==list(range(ne))
    pos={b:i for i,b in enumerate(order)}
    nv=K+ne+1            # lengths, h per edge, mu
    def V(i=None,k=1.0):
        v=np.zeros(nv+1)
        if i is not None: v[i]=k
        return v
    def const(c): v=np.zeros(nv+1); v[-1]=c; return v
    ln=[V(i) for i in range(K)]; mu=V(nv-1)
    lo=[sum(ln[:i],const(0)) for i in range(K+1)]
    eq=[];ub=[]
    for g,bl in T['groups'].items(): eq.append(sum((ln[pos[b]] for b in bl),const(0))-const(share[g]))
    eq.append(ln[pos['u']])
    for b in order:
        if b!='u': ub.append(mu-ln[pos[b]])
    ends=[]
    for e,(x,y) in enumerate(edges):
        if pos[x[0]]>pos[y[0]]: x,y=y,x
        k=lev[e]; assert pos[x[0]]<=k<pos[y[0]]
        bd=lo[k+1]; h=V(K+e); free=0; pts=[]
        for (b,end),p in ((x,bd-h),(y,bd+h)):
            i=pos[b]; pts.append((b,end,p))
            if b=='u': eq.append(p-lo[i]); continue
            if pins[b][0]==end: eq.append(p-lo[i]-(ln[i] if pins[b][1] else const(0)))
            else:
                free+=1; ub.append(lo[i]+mu-p); ub.append(p-lo[i]-ln[i]+mu)
        if free==0: eq.append(h)
        ends.append(pts)
    # structural conditions of page three
    fr={}
    used={(b,end) for x,y in edges for b,end in (x,y)}
    for b in order:
        if b=='u': continue
        assert sum((b,z) in used and pins[b][0]!=z for z in (0,1))<=1, 'two free cut ends'
    if t is not None:
        i=pos['s2']; assert ('s2',1) not in used
        ub.append(lo[i]+mu-const(t)); ub.append(const(t)-lo[i]-ln[i]+mu)
    if least: ub.append(const(least)-ln[pos['s0']])
    A=np.array(ub);B=np.array(eq)
    c=np.zeros(nv); c[-1]=-1
    r=linprog(c,A_ub=A[:,:-1],b_ub=-A[:,-1],A_eq=B[:,:-1],b_eq=-B[:,-1],bounds=[(None,None)]*(nv-1)+[(None,1)],method='highs')
    if r.status!=0: return None
    z=np.append(r.x,1.0)
    return (r.x[-1],{b:float(ln[pos[b]]@z) for b in order},[[(b,end,float(p@z)) for b,end,p in pts] for pts in ends])
def inside(cell,p,eps=1e-10):
    M=np.array([np.subtract(v,cell[0]) for v in cell[1:]]).T
    w=np.linalg.solve(M,np.subtract(p,cell[0])); return min(w)>-eps and sum(w)<1+eps
def sh(a,s): return dict(s=s,a=a,b=1-a-s)
if __name__=='__main__':
    inner,ends=load(); random.seed(1)
    for name,L,keys in (('ends',ends,lambda p:(sh(p[0],p[1]),None)),('inner',inner,lambda p:(sh(p[0],p[1]),p[2]))):
        worst=1;cache={}
        for cell,T in L:
            for p in cell:
                k=(T['id'],tuple(p))
                if k not in cache:
                    r=solve(T,*keys(p)); assert r and r[0]>1e-9,(name,k,r); cache[k]=r[0]
                    if name=='ends': assert r[1]['s0']>=0.06-1e-9
                worst=min(worst,cache[k])
        print(name,len(L),'cells, smallest corner margin',worst)
    # s0 >= 0.06 at the corners (a condition of page seven section 3)
    least=1
    for cell,T in ends:
        for p in cell:
            r=solve(T,sh(*p)); least=min(least,r[1]['s0'])
    print('ends: smallest s0 at a max-margin point',least)
    # coverage by random points, not by volumes
    A=np.array
    def cover(L,draw,n):
        M=[];base=[]
        for cell,T in L:
            base.append(cell[0]); M.append(np.linalg.inv(A([np.subtract(v,cell[0]) for v in cell[1:]]).T))
        base=A(base);M=A(M);miss=0
        for _ in range(n):
            p=draw(); w=np.einsum('cij,cj->ci',M,p-base)
            if not np.any((w.min(1)>-1e-9)&(w.sum(1)<1+1e-9)): miss+=1;print('MISS',p)
        return miss
    def de():
        while True:
            a,s=random.uniform(.1,.45),random.uniform(.1,.8)
            if a<=(1-s)/2: return A([a,s])
    def di():
        while True:
            a,s=random.uniform(.1,.8),random.uniform(.1,.8)
            if a+s<=.9: return A([a,s,random.uniform(.05,.95)])
    print('points outside every cell: ends',cover(ends,de,100000),'inner',cover(inner,di,100000))
