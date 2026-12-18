# Mining the working labellings.  For every deep (T,v), n <= M+1: among placements with 0 on v that allow "one leaf last"
# (leaf removal by Lemma IC leaving a buildable placement), does some placement have shape S?  One sentence per shape.
import sys,itertools
sys.argv=[sys.argv[0],sys.argv[1] if len(sys.argv)>1 else '9']
exec(open('../gog/levels.py').read().split('level={')[0])
from collections import Counter,defaultdict
def ahu(adj,r,p=-1): return '('+''.join(sorted(ahu(adj,c,r) for c in adj[r] if c!=p))+')'
B={(0,)}; BL={(0,)}     # LDPT-buildable ; buildable by one-leaf moves only
SH=['any','Lonly: whole build uses one-leaf moves only','top: neighbours of 0 are the largest labels','len1: last leaf has length 1','len<=2','nbr: last leaf hangs on a neighbour of 0','right: last leaf label > its parent','Lonly+top']
for m in range(2,M+1):
    got=defaultdict(set); deg={}; new=[]; newL=[]
    for pos in all_graceful(m):
        adj=[[] for _ in range(m+1)]
        for i,p in enumerate(pos): adj[p].append(p+i+1); adj[p+i+1].append(p)
        lv=[v for v in range(m+1) if len(adj[v])==1]
        one=[(a,remove(pos,{a})) for a in lv]
        okB=[a for a,q in one if q and q in B]; okL=[a for a,q in one if q and q in BL]
        inB=bool(okB)
        if not inB:
            sets=[set(S) for S in itertools.combinations(lv,2)]+[{w,adj[w][0]} for w in lv if len(adj[adj[w][0]])==2]
            if m>3: sets+=[set(S) for S in itertools.combinations(lv,3)]
            inB=m>2 and any((q:=remove(pos,S)) and q in B for S in sets)
        if inB: new.append(pos)
        if okL: newL.append(pos)
        if not okB: continue
        key=None
        for v in (0,m):
            if len(adj[v])==1 or any(len(adj[c])==1 for c in adj[v]): continue
            if v==m: continue   # mirror image is also enumerated; look only at 0 on the left
            if key is None: key=min(ahu(adj,x) for x in range(m+1))
            o=(key,ahu(adj,v)); deg[o]=len(adj[v]); d=len(adj[0])
            top=sorted(adj[0])==list(range(m-d+1,m+1))
            for a in okB:
                par=adj[a][0]; k=abs(a-par)
                f={'any'}
                if a in okL: f.add(SH[1])
                if top: f.add(SH[2])
                if k==1: f.add(SH[3])
                if k<=2: f.add(SH[4])
                if par in adj[0]: f.add(SH[5])
                if a>par: f.add(SH[6])
                if a in okL and top: f.add(SH[7])
                got[o]|=f
    B.update(new); BL.update(newL)
    for name,sel in (('bridge',lambda o:deg[o]==2),('deg>=3',lambda o:deg[o]>=3)):
        os=[o for o in got if sel(o)]
        if os: print('n=%d %-7s pairs=%d | '%(m+1,name,len(os))+'  '.join('%s:%d'%(s.split(':')[0],sum(s in got[o] for o in os)) for s in SH[1:]),flush=True)
        for s in SH[1:]:
            bad=[o for o in os if s not in got[o]]
            if bad and name=='deg>=3' and len(bad)<=3: print('      fails',s.split(':')[0],[(o[1]) for o in bad])
