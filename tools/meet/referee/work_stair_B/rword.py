# Restricted words: f a permutation of 1..lam, slot v owns f(v), v -> v+f(v), and v+f(v) <= lam-1+R.  Trades: f(i)=j-i<f(j) <-> f(j)=j-i<f(i).
# For each lam, R: number of components under trades, and dead components: those with no winning word.
# win = one jump of a shorter bracket puts a slot below e, or slot lam-1, into the block of e (e = owner of lam), or e = 0.
import sys
def win(f,lam):
    e=f.index(lam)
    if e==0: return True
    up=lambda x:(lambda s:[s.append(s[-1]+f[s[-1]]) for _ in iter(lambda:s[-1]<lam,False)] and s)([x])
    for t in range(e):
        if f.index(e-t) in up(t): return True
    b=lam-1-f[lam-1]
    return b>=0 and e in up(b)
lo,hi=(3,int(sys.argv[1])) if len(sys.argv)<3 else (int(sys.argv[1]),)*2
for lam in range(lo,hi+1):
    out=[]
    for R in (range(2,lam) if len(sys.argv)<3 else [int(sys.argv[2])]):
        W={}; 
        def gen(v,used,f):
            if v==lam: W[tuple(f)]=len(W); return
            for g in range(1,min(lam,lam-1+R-v)+1):
                if not used>>g&1: gen(v+1,used|1<<g,f+[g])
        gen(0,0,[])
        uf=list(range(len(W)))
        def find(x):
            while uf[x]!=x: uf[x]=uf[uf[x]]; x=uf[x]
            return x
        for f,i in W.items():
            for v in range(lam):
                k=f[v]
                if v+k<lam and f[v+k]>k:
                    g=list(f); g[v],g[v+k]=g[v+k],g[v]; uf[find(i)]=find(W[tuple(g)])
        comp={find(i) for i in uf}; good={find(i) for f,i in W.items() if win(f,lam)}
        if comp-good and len(sys.argv)>2: print('  a dead word (owners of slots 0..):',min(f for f,i in W.items() if find(i) in comp-good))
        out.append(f"R={R}:{len(W)}w {len(comp)}c {len(comp-good)}d")
    print(lam,' | '.join(out),flush=True)
