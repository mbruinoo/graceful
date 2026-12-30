"""Coverage controls: with polyhedra removed the checker must report gaps."""
exec(open('cover.py').read().split("if __name__")[0])
for p in [(0,0,1),(1,0,1)]:
    for name,keep in (('all',lambda r:True),('one-piece-per-leg certs removed',lambda r:sum(r[1])>3),('every second certificate removed',None)):
        L=big[p][::2] if keep is None else [r for r in big[p] if keep(r)]
        q,inf=run(L,18,None,p)
        print(p,name,': uncovered single points',len(q),'infinite pieces',len(inf),flush=True)
