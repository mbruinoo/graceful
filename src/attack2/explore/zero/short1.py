# Which deep (T,v) have NO labelling with 0 on v and a last leaf of length <= K (first layer: Lemma IC test only;
# second layer: the remainder is LDPT-buildable)?  Also: does T have an interlaced (alpha) labelling at all / with 0 on v.
import sys,itertools
sys.argv=[sys.argv[0],sys.argv[1] if len(sys.argv)>1 else '9']
exec(open('../gog/levels.py').read().split('level={')[0])
from collections import defaultdict
def ahu(adj,r,p=-1): return '('+''.join(sorted(ahu(adj,c,r) for c in adj[r] if c!=p))+')'
B={(0,)}
for m in range(2,M+1):
    deg={}; first=defaultdict(lambda:99); second=defaultdict(lambda:99); alphaT=set(); alphaV=set(); new=[]; trees=set()
    for pos in all_graceful(m):
        adj=[[] for _ in range(m+1)]
        for i,p in enumerate(pos): adj[p].append(p+i+1); adj[p+i+1].append(p)
        lv=[v for v in range(m+1) if len(adj[v])==1]
        one={a:remove(pos,{a}) for a in lv}
        inB=any(q and q in B for q in one.values())
        if not inB and m>2:
            sets=[set(S) for S in itertools.combinations(lv,2)]+[{w,adj[w][0]} for w in lv if len(adj[adj[w][0]])==2]
            if m>3: sets+=[set(S) for S in itertools.combinations(lv,3)]
            inB=any((q:=remove(pos,S)) and q in B for S in sets)
        if inB: new.append(pos)
        key=min(ahu(adj,x) for x in range(m+1)); trees.add(key)
        isalpha=any(all(p<g<=p+i+1 for i,p in enumerate(pos)) for g in range(1,m+1))
        if isalpha: alphaT.add(key)
        if len(adj[0])==1 or any(len(adj[c])==1 for c in adj[0]): continue
        o=(key,ahu(adj,0)); deg[o]=len(adj[0])
        if isalpha: alphaV.add(o)
        for a in lv:
            if one[a]:
                k=abs(a-adj[a][0]); first[o]=min(first[o],k)
                if one[a] in B: second[o]=min(second[o],k)
    B.update(new)
    for name,sel in (('bridge',lambda o:deg[o]==2),('deg>=3',lambda o:deg[o]>=3)):
        os=[o for o in deg if sel(o)]
        if not os: continue
        c=lambda d,K:sum(d[o]<=K for o in os)
        print('n=%d %-7s pairs=%d | first layer k<=1:%d k<=2:%d k<=3:%d any:%d | with buildable remainder k<=1:%d k<=2:%d k<=3:%d any:%d | T has alpha:%d, alpha with 0 on v:%d'%(
          m+1,name,len(os),c(first,1),c(first,2),c(first,3),c(first,98),c(second,1),c(second,2),c(second,3),c(second,98),sum(o[0] in alphaT for o in os),sum(o in alphaV for o in os)),flush=True)
        for o in os:
            if first[o]>1 and (name=='deg>=3' or m<=7): print('     no k=1 (first layer): min k=%s  alphaT=%s  v-rooted %s'%(first[o],o[0] in alphaT,o[1]))
    print('   n=%d trees=%d with alpha=%d'%(m+1,len(trees),len(alphaT)))
