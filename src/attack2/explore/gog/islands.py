import sys
sys.argv=[sys.argv[0],'9']
exec(open('levels.py').read().replace("import pickle","").replace("pickle.dump(level,open('levels_%d.pkl'%M,'wb'))",""))
from collections import Counter
for m in range(2,10):
    P=[p for p in level if len(p)==m]; par={p:p for p in P}
    def f(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    deg=Counter()
    for p in P:
        for k in range(m):
            q=list(p); q[k]+=1; q=tuple(q)
            if q in par: par[f(p)]=f(q); deg[p]+=1; deg[q]+=1
    comp=Counter(f(p) for p in P); sizes=sorted(comp.values(),reverse=True)
    star=f(tuple([0]*m)); big=max(comp,key=comp.get)
    st=[p for p in P if level[p]==99]
    print('m',m,'labellings',len(P),'islands',len(comp),'largest',sizes[0],'star in largest',star==big,'isolated dots',sum(1 for s in sizes if s==1),'next sizes',sizes[1:6],
          '| stuck',len(st),'stuck off main',sum(1 for p in st if f(p)!=big),'mean slides stuck %.2f all %.2f'%((sum(deg[p] for p in st)/len(st)) if st else 0,sum(deg[p] for p in P)/len(P)),
          '| share off main by level',{l:round(sum(1 for p in P if level[p]==l and f(p)!=big)/max(1,sum(1 for p in P if level[p]==l)),2) for l in sorted(set(level[p] for p in P))})
