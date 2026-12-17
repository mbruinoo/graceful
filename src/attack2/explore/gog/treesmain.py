import sys
sys.argv=[sys.argv[0],'9']
exec(open('levels.py').read().replace("import pickle","").replace("pickle.dump(level,open('levels_%d.pkl'%M,'wb'))",""))
exec(open('analyse.py').read().split("def cross")[0].split("level=pickle")[1].split("\n",1)[1])
from collections import Counter, defaultdict
for m in range(5,10):
    P=[p for p in level if len(p)==m]; par={p:p for p in P}
    def f(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for p in P:
        for k in range(m):
            q=list(p); q[k]+=1; q=tuple(q)
            if q in par: par[f(p)]=f(q)
    star=f(tuple([0]*m)); trees=defaultdict(set)
    for p in P: trees[canon(p)].add(f(p))
    onlyoff=[t for t in trees if star not in trees[t]]
    isl=defaultdict(set)
    for p in P: isl[f(p)].add(canon(p))
    print('m',m,'trees',len(trees),'trees with a labelling in the main island',len(trees)-len(onlyoff),'islands',len(isl),'trees per small island',sorted(len(v) for k,v in isl.items() if k!=star)[:12],'...')
