# check.py: second check of a cover written by cover.py, sharing no code with it. Variables here are the boundary
# positions x0..x7 of the line. usage: python3 check.py c10.json
# Checks (1) every cell's block order, assignment and pins give a rough labelling at all four corners (hence, by
# convexity, in the whole cell), with the asked end strictly inside its block; (2) the cells' volumes add up to the
# volume of the whole range (they come from bisecting three tetrahedra, so they do not overlap).
import sys,json
import numpy as np
from scipy.optimize import linprog
D=json.load(open(sys.argv[1]));delta=D['delta'];tlo=D['tlo']
# block 0 = junction; stretch k = blocks 2k+1 (next to the junction), 2k+2 (outer); stretch 0 carries the asked end
EDGES=[((0,None),(1,0)),((1,1),(2,0)),((0,None),(3,0)),((3,1),(4,0)),((0,None),(5,0)),((5,1),(6,0))]
def good(T,pt):
    order,assign,pinend,pintop=T;a,s,t=pt;length={0:s,1:a,2:1-a-s}
    assert sorted(order)==list(range(7)) and sorted(assign)==list(range(6))
    if pinend[2]!=0: return False
    where={b:i for i,b in enumerate(order)}
    N=8+6                                   # x0..x7, one point variable per edge for the lower end
    def x(i):
        v=np.zeros(N);v[i]=1;return v
    E=[(x(0),0),(x(7),1)];U=[]              # equalities (row, value), inequalities row<=0
    lo=lambda b:x(where[b]); hi=lambda b:x(where[b]+1)
    E.append((hi(0)-lo(0),0))
    for k in range(3):
        b1,b2=2*k+1,2*k+2
        E.append((hi(b1)-lo(b1)+hi(b2)-lo(b2),length[k]))
    for b in range(1,7): U.append((lo(b)-hi(b),-0.004))
    for n,(e1,e2) in enumerate(EDGES):
        lv=assign[n];bd=x(lv+1)
        low,high=(e1,e2) if where[e1[0]]<where[e2[0]] else (e2,e1)
        if not where[low[0]]<=lv<where[high[0]]: return False
        p=x(8+n);q=2*bd-p; free=0
        for (b,end),pnt in ((low,p),(high,q)):
            if b==0: E.append((pnt-lo(0),0))
            elif pinend[b]==end: E.append((pnt-(hi(b) if pintop[b] else lo(b)),0))
            else:
                free+=1;m=0.08*(hi(b)-lo(b))
                U.append((lo(b)+m-pnt,0));U.append((pnt-hi(b)+m,0))
        if not free: E.append((p-bd,0))
    m=0.03*(hi(2)-lo(2));U.append((lo(2)+m,t));U.append((m-hi(2),-t))
    r=linprog(np.zeros(N),A_ub=np.array([u for u,_ in U]),b_ub=[v for _,v in U],A_eq=np.array([e for e,_ in E]),
              b_eq=[v for _,v in E],bounds=[(0,1)]*N,method='highs')
    return r.status==0
cache={};bad=0;V=0
for cell,i in D['leaves']:
    for p in cell:
        k=(i,tuple(p))
        if k not in cache: cache[k]=good(D['types'][i],p)
        if not cache[k]: bad+=1
    V+=abs(np.linalg.det(np.array([np.subtract(cell[j],cell[0]) for j in (1,2,3)])))/6
whole=0.5*(1-3*delta)**2*(1-2*tlo)
print('delta=%g: %d cells, %d types, corner failures %d, volume %.12f of %.12f'%(delta,len(D['leaves']),len(D['types']),bad,V,whole))
sys.exit(int(bool(bad>0 or abs(V-whole)>1e-6*whole)))
