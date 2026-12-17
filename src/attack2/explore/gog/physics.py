import sys
sys.argv=[sys.argv[0],'8']
exec(open('levels.py').read().replace("import pickle","").replace("pickle.dump(level,open('levels_%d.pkl'%M,'wb'))",""))
from collections import defaultdict
for m in (7,8):
    by=defaultdict(list)
    for p,l in level.items():
        if len(p)!=m: continue
        mids=[q+(i+1)/2 for i,q in enumerate(p)]
        com=sum(mids)/m; tilt=abs(com-m/2)
        wcom=sum(mid*(i+1) for i,mid in enumerate(mids))/sum(range(1,m+1)); wtilt=abs(wcom-m/2)
        spread=sum((x-com)**2 for x in mids)/m
        deg=defaultdict(int)
        for i,q in enumerate(p): deg[q]+=1; deg[q+i+1]+=1
        hub=max(range(m+1),key=lambda v:deg[v]); hubpos=abs(hub-m/2)
        by[l].append((tilt,wtilt,spread,hubpos,max(deg.values())))
    print('m',m)
    for l in sorted(by):
        v=by[l]; n=len(v); print('  level',l,'n',n,'tilt %.2f  weighted tilt %.2f  spread %.2f  hub distance from middle %.2f  max degree %.2f'%tuple(sum(x[k] for x in v)/n for k in range(5)), ' tilt range %.2f-%.2f'%(min(x[0] for x in v),max(x[0] for x in v)))
