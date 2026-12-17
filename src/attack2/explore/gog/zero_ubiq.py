# Which vertices can carry label 0?  Compare with Van Bussel 2004 Table 2 (non-0-ubiquitous counts
# n=6..10: 1,1,3,3,4), and repeat with only placements of build level 1 / level <=2.
import pickle,sys
from collections import defaultdict
d=pickle.load(open('levels_9.pkl','rb'))
def ahu(adj,r,p=-1):
    return '('+''.join(sorted(ahu(adj,c,r) for c in adj[r] if c!=p))+')'
by=defaultdict(dict)   # m -> treekey -> {'orb':set, 'z':{levelcap:set}}
for pos,lv in d.items():
    m=len(pos)
    if m<5: continue
    adj=[[] for _ in range(m+1)]
    for i,p in enumerate(pos):
        adj[p].append(p+i+1); adj[p+i+1].append(p)
    roots=[ahu(adj,v) for v in range(m+1)]
    key=min(roots)
    e=by[m].setdefault(key,{'orb':set(roots),'all':set(),'l1':set(),'l2':set(),'adj':adj})
    for name,v0 in (('all',roots[0]),):
        e['all'].add(v0); e['all'].add(roots[m])   # complement swaps 0 and m
        if lv is not None and lv<=1: e['l1'].add(v0); e['l1'].add(roots[m])
        if lv is not None and lv<=2: e['l2'].add(v0); e['l2'].add(roots[m])
for m in sorted(by):
    T=by[m]; out=[m+1,len(T)]
    for name in ('all','l2','l1'):
        bad=[k for k,e in T.items() if e[name]!=e['orb']]
        miss=sum(len(e['orb']-e[name]) for e in T.values())
        out+= [len(bad),miss]
    print('n=%d trees=%d | all: nonubiq=%d missing orbits=%d | level<=2: %d, %d | level 1: %d, %d'%tuple(out))
    if m<=6:
        for k,e in T.items():
            if e['all']!=e['orb']:
                print('   tree',sorted((a,b) for a in range(m+1) for b in e['adj'][a] if a<b),'degrees',sorted(map(len,e['adj'])))
