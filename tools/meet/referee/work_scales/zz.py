"""Referee A: the seven-edge start and the rigid zigzag."""
import itertools
def check(M=600,aslaid=False,first=('l','h','h')):
    E=[((a,int(x)),(b,int(y))) for a,x,b,y in [s.replace('-','') for s in 'l0-h0 h0-l1 l1-h1 h1-l2 l2-h2 l3-h4 l0-h5'.split()]]
    for r in range(3):
        s=first[r];o='h' if s=='l' else 'l'
        for i in range(1,M):
            E+=[((s,3*i+r),(o,3*i+r)),((o,3*i+r),(s,3*i+3+r))]
    deg={};par={}
    def f(x):
        while par.setdefault(x,x)!=x: par[x]=par[par[x]];x=par[x]
        return x
    cyc=0;pl=[]
    for a,b in E:
        assert a[0]!=b[0]
        pl.append(a[1]+b[1])
        for q in (a,b): deg[q]=deg.get(q,0)+1
        if f(a)==f(b): cyc+=1
        else: par[f(a)]=f(b)
    lim=5*M
    places=all(pl.count(z)==1 for z in range(200))
    nums=all((s,x) in deg for s in 'lh' for x in range(2*M))
    print('copies start',first,'places<200 once',places,'numbers all',nums,'max degree',max(deg.values()),'over',[q for q in deg if deg[q]>2],'cycles',cyc,'pieces',len({f(q) for q,d in deg.items() if q[1]<2*M}))
for fs in itertools.product('lh',repeat=3): check(first=fs)
# exact search, every L, both variants
def solve(L,first,keep):
    cap={(s,i):2 for i in range(L) for s in 'lh'};comp={}
    if keep: cap[('l',0)]=1
    for r in range(3):
        for s in 'lh': cap[(s,L+r)]=1 if s==first[r] else 0; comp[(s,L+r)]=('c',r)
    for q in cap: comp.setdefault(q,q)
    want=[2*L+1]+list(range(2*L-1,-1,-1)); nodes=list(cap); E=[]
    def go(rem):
        if not rem: return True
        best=None
        for z in rem:
            O=[((('l',x)),('h',z-x)) for x in range(z+1) if cap.get(('l',x),0) and cap.get(('h',z-x),0) and comp[('l',x)]!=comp[('h',z-x)]]
            if best is None or len(O)<len(best[1]): best=(z,O)
            if not O: return False
        z,O=best;rem2=[y for y in rem if y!=z]
        for a,b in O:
            old=dict(comp);cb=comp[b];ca=comp[a]
            for q in nodes:
                if comp[q]==cb: comp[q]=ca
            cap[a]-=1;cap[b]-=1;E.append(a+b)
            if go(rem2): return True
            E.pop();cap[a]+=1;cap[b]+=1;comp.clear();comp.update(old)
        return False
    return go(want)
for keep in (False,True):
    for L in range(3,13):
        ok=[''.join(f) for f in itertools.product('lh',repeat=3) if solve(L,f,keep)]
        print('keep' if keep else 'free','L',L,'solvable for head sides',ok,flush=True)
