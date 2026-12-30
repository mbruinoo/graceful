import sys,random,time,collections
from mine import *
def code(adj):
    n=len(adj);deg=[len(a) for a in adj];layer=[i for i in range(n) if deg[i]<=1];left=n
    while left>2:
        left-=len(layer);nxt=[]
        for v in layer:
            for w in adj[v]:
                deg[w]-=1
                if deg[w]==1:nxt.append(w)
        layer=nxt
    def enc(v,p):return '('+''.join(sorted(enc(w,v) for w in adj[v] if w!=p))+')'
    return min(enc(c,None) for c in layer)
load(int(sys.argv[1]));rng=random.Random(1)
level=[[[]]];t0=time.time()
for n in range(2,int(sys.argv[2])+2):
    new={}
    for adj in level:
        for v in range(n-1):
            a=[list(x) for x in adj];a[v].append(n-1);a.append([v])
            new.setdefault(code(a),a)
    level=list(new.values())
    bad=0
    for a in level:
        try:run(a,rng)
        except NoPiece as e:
            bad+=1
            if bad<4:print('NOPIECE',e)
    print('edges',n-1,'trees',len(level),'without piece',bad,'lines used',len(used),dict(stats),int(time.time()-t0),'s',flush=True)
