# Build sets under: L (one leaf), D (two leaves), P (pendant pair: new vertex on an old one + new leaf on it).
# D and P together = "open two labels, add any two new vertices".  Then: which vertices can carry 0?
# Usage: python3 ldp.py M     (LIVE=1 prints JSON progress lines for the relay)
import sys,itertools,json,time,os,pickle
from collections import Counter,defaultdict
exec(open('levels.py').read().split('level={')[0].replace('M=int(sys.argv[1])','M=int(sys.argv[1])'))
LIVE=os.environ.get('LIVE'); last=[0.0]
LD={(0,)}; LDP={(0,)}; L1={(0,)}
old=pickle.load(open('levels_9.pkl','rb'))
def ahu(adj,r,p=-1): return '('+''.join(sorted(ahu(adj,c,r) for c in adj[r] if c!=p))+')'
for m in range(2,M+1):
    G=all_graceful(m); T={}; cnt=Counter(); n=0
    for pos in G:
        n+=1; adj=[[] for _ in range(m+1)]
        for i,p in enumerate(pos): adj[p].append(p+i+1); adj[p+i+1].append(p)
        leaves=[v for v in range(m+1) if len(adj[v])==1]
        one=[remove(pos,{a}) for a in leaves]; l1=any(q in L1 for q in one if q)
        ld=any(q in LD for q in one if q); ldp=any(q in LDP for q in one if q)
        two=[remove(pos,{a,b}) for a,b in itertools.combinations(leaves,2)] if m>2 else []
        ld=ld or any(q in LD for q in two if q); ldp=ldp or any(q in LDP for q in two if q)
        if not ldp and m>2:
            for w in leaves:
                x=adj[w][0]
                if len(adj[x])==2:
                    q=remove(pos,{w,x})
                    if q and q in LDP: ldp=True;break
        if l1: L1.add(pos)
        if ld: LD.add(pos)
        if ldp: LDP.add(pos)
        stuck = old.get(pos)==99 if m<=9 else None
        cnt['all']+=1; cnt['LD']+=ld; cnt['LDP']+=ldp; cnt['notLD']+=not ld; cnt['notLD_resc']+=(ldp and not ld)
        if stuck: cnt['stuck']+=1; cnt['stuck_LD']+=ld; cnt['stuck_LDP']+=ldp
        roots=[ahu(adj,v) for v in range(m+1)]; key=min(roots)
        e=T.setdefault(key,{'orb':set(roots),'all':set(),'LD':set(),'LDP':set(),'ex':pos})
        for nm,f in (('all',True),('LD',ld),('LDP',ldp)):
            if f: e[nm].add(roots[0]); e[nm].add(roots[m])
        if LIVE and time.time()-last[0]>0.6:
            last[0]=time.time()
            print(json.dumps({'msg':'%d edges: %s'%(m,'built with pendant pair' if (ldp and not ld) else ('built' if ld else 'not built')),'done':n,'total':len(G),'cum':[cnt['LD'],cnt['LDP']-cnt['LD'],cnt['all']-cnt['LDP']],'legend':['built','built with pendant pair','not built'],'edges':[[p,p+i+1,0 if ld else 1] for i,p in enumerate(pos)]}),flush=True)
    if LIVE: print(json.dumps({'msg':'%d edges: all checked'%m,'done':n,'total':len(G),'cum':[cnt['LD'],cnt['LDP']-cnt['LD'],cnt['all']-cnt['LDP']],'legend':['built','built with pendant pair','not built']}),flush=True); time.sleep(1.2)
    z={nm:(sum(1 for e in T.values() if e[nm]!=e['orb']),sum(len(e['orb']-e[nm]) for e in T.values())) for nm in ('all','LD','LDP')}
    print('m=%d placements=%d LD=%d LDP=%d | notLD=%d rescued by P=%d | stuck=%d of which LD=%d LDP=%d | trees=%d; trees missing a 0-orbit (trees,orbits): all=%s LD=%s LDP=%s'%(m,cnt['all'],cnt['LD'],cnt['LDP'],cnt['notLD'],cnt['notLD_resc'],cnt['stuck'],cnt['stuck_LD'],cnt['stuck_LDP'],len(T),z['all'],z['LD'],z['LDP']),flush=True)
    if m>=5:
        for k,e in T.items():
            if e['LDP']!=e['orb'] and e['all']==e['orb']: print('   extra tree (0-ubiquitous but not via LDP): example placement',e['ex'],'missing',len(e['orb']-e['LDP']),flush=True)
if LIVE: print(json.dumps({'msg':'%d edges: all checked'%M,'done':n,'total':len(G),'cum':[cnt['LD'],cnt['LDP']-cnt['LD'],cnt['all']-cnt['LDP']],'end':'done'}),flush=True)
