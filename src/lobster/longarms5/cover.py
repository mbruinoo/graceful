# cover.py: is there, for EVERY three stretches a, b, s (a+b+s=1, each >= DELTA) and every position t, a rough labelling
# with every stretch in 2 pieces and the far end of s at t? For a fixed block order, assignment and pinned ends the
# allowed (lengths, t) form a convex set (all conditions are linear), so a tetrahedron is covered if one type works at its
# four corners. Types are found by ./root; the check is an LP. usage: python3 cover.py DELTA seconds [out.json]
import sys,subprocess,time,json,itertools
import numpy as np
from scipy.optimize import linprog
DELTA=float(sys.argv[1]);LIMIT=float(sys.argv[2]);MARG=0.08;TLO=0.05;MU=0.004;REND=0.03
EDGES=[(0,0,1,0),(1,1,2,0),(0,0,3,0),(3,1,4,0),(0,0,5,0),(5,1,6,0)]  # block, end, block, end; block 0 = the junction
def feasible(T,pt):
    ord_,lev,rig,top=T;a,s,t=pt;b=1-a-s;L=[s,a,b]   # stretch 0 (s) carries the asked end, in block 2
    n=13  # 6 lengths, 6 half-distances h
    pos={blk:i for i,blk in enumerate(ord_)}
    def vec(): return np.zeros(12)
    def lo(blk):
        v=vec()
        for c in ord_[:pos[blk]]:
            if c: v[c-1]=1
        return v
    def hi(blk):
        v=lo(blk)
        if blk: v[blk-1]+=1
        return v
    Aub=[];bub=[];Aeq=[];beq=[]
    for k in range(3):
        v=vec();v[2*k]=v[2*k+1]=1;Aeq.append(v);beq.append(L[k])
    for e,(x,xe,y,ye) in enumerate(EDGES):
        if pos[x]>pos[y]: x,xe,y,ye=y,ye,x,xe
        lv=lev[e]
        if not(pos[x]<=lv<pos[y]): return False
        l=hi(ord_[lv]);h=vec();h[6+e]=1;free=0
        for blk,end,pnt in ((x,xe,l-h),(y,ye,l+h)):
            if blk==0: Aeq.append(pnt-lo(0));beq.append(0)
            elif rig[blk]==end: Aeq.append(pnt-(hi(blk) if top[blk] else lo(blk)));beq.append(0)
            else:
                free+=1;d=MARG*(hi(blk)-lo(blk))
                Aub.append(lo(blk)+d-pnt);bub.append(0);Aub.append(pnt-hi(blk)+d);bub.append(0)
        if not free: Aeq.append(h);beq.append(0)
    if rig[2]!=0: return False          # the asked end is strictly inside its block, never pinned to a rim
    d=REND*(hi(2)-lo(2));Aub.append(lo(2)+d);bub.append(t);Aub.append(-(hi(2)-d));bub.append(-t)
    r=linprog(np.zeros(12),A_ub=np.array(Aub) if Aub else None,b_ub=bub or None,A_eq=np.array(Aeq),b_eq=beq,
              bounds=[(MU,None)]*6+[(0,None)]*6,method='highs')
    return r.status==0
def search(pt,seed):
    a,s,t=pt;b=1-a-s
    try:o=subprocess.run(['./root','path','1','2','6','300000',str(seed),'%.6f,%.6f,%.6f'%(s,a,b),'%.6f'%t],capture_output=True,text=True,timeout=20,env={'TYPE':'1','MARGIN':'0.1','FREEROOT':'1'}).stdout
    except subprocess.TimeoutExpired: return None
    for l in o.splitlines():
        if l.startswith('TYPE'):
            return tuple(tuple(int(x) for x in p.split()) for p in l[4:].split('|'))
types=[];uses=[];cache={}
def ok(i,p):
    k=(i,p)
    if k not in cache: cache[k]=feasible(types[i],p)
    return cache[k]
def cover_one(V):
    for i in sorted(range(len(types)),key=lambda i:-uses[i]):
        if all(ok(i,p) for p in V): uses[i]+=1;return i
    return None
d=DELTA
tri=[(1-2*d,d),(d,d),(d,1-2*d)]  # (a, s) corners
P=[(a,s,TLO) for a,s in tri];Q=[(a,s,1-TLO) for a,s in tri]
tets=[(P[0],P[1],P[2],Q[0]),(P[1],P[2],Q[0],Q[1]),(P[2],Q[0],Q[1],Q[2])]
def vol(V): return abs(np.linalg.det(np.array([np.subtract(V[i],V[0]) for i in (1,2,3)])))/6
total=sum(map(vol,tets));done=0;stuck=[];start=time.time();seed=0;last=start
leaves=[];import heapq
heap=[(-vol(v),n,v,0) for n,v in enumerate(tets)];cnt=len(heap);heapq.heapify(heap)
while heap and time.time()-start<LIMIT:
    _,_,V,depth=heapq.heappop(heap)
    i=cover_one(V)
    if i is None and depth>=3:
        c=tuple(np.round(np.mean(V,axis=0),6));cands=[c]+[tuple(np.round(0.7*np.array(v)+0.3*np.array(c),6)) for v in V]
        for p in cands[:1 if depth<9 else 3]:
            if any(ok(j,p) and sum(ok(j,v) for v in V)>=3 for j in range(len(types))): continue
            seed+=1;T=search(p,seed)
            if T and T not in types: types.append(T);uses.append(0)
        i=cover_one(V)
    if i is not None: done+=vol(V);leaves.append([[list(map(float,v)) for v in V],i])
    elif depth>=30: stuck.append(V)
    else:
        e=max(itertools.combinations(range(4),2),key=lambda e:np.linalg.norm(np.subtract(V[e[0]],V[e[1]])))
        m=tuple(np.round((np.array(V[e[0]])+np.array(V[e[1]]))/2,9))
        for k in e:
            W=list(V);W[k]=m;cnt+=1;heapq.heappush(heap,(-vol(W),cnt,tuple(W),depth+1))
    if time.time()-last>60:
        last=time.time();print('%.0fs covered %.4f of the volume, %d types, %d cells waiting, %d stuck'%(last-start,done/total,len(types),len(heap),len(stuck)),flush=True)
print('END delta=%g covered %.6f, %d types, %d cells waiting, %d stuck, %.0fs'%(d,done/total,len(types),len(heap),len(stuck),time.time()-start))
if len(sys.argv)>3: json.dump({'delta':DELTA,'tlo':TLO,'types':types,'leaves':leaves},open(sys.argv[3],'w'),separators=(',',':'))
