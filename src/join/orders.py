# orders.py N : building orders read backwards, on every rooted tree T with N nodes, deg v >= 3, T no star.  A rule names the leaf y (or leaves) to take off; the step is
# certified when T - y has a line ready at y's parent (table ../count/out/r(N-1)).  Prints for each rule: trees where some named leaf fails, first one, least count over trees.
import sys; sys.path.insert(0,'../w3'); from plant import trees,parse
from collections import defaultdict
def norm(ch,u,y,p): return ('[' if u==p else '(')+''.join(sorted(norm(ch,w,y,p) for w in ch[u] if w!=y))+(']' if u==p else ')')
def info(t):
    ch=parse(t); m=len(ch); par=[-1]*m; dep=[0]*m; arm=[0]*m; h=[0]*m
    for u in range(m):
        for w in ch[u]: par[w]=u; dep[w]=dep[u]+1; arm[w]=arm[u] or w
    for u in range(m-1,0,-1): h[par[u]]=max(h[par[u]],h[u]+1)
    return ch,par,dep,arm,h
def legsonly(ch,par): return all(len(ch[par[y]])==1 for y in range(1,len(ch)) if not ch[y] and par[y])
def best(Y,f): b=max(map(f,Y)); return [y for y in Y if f(y)==b]
if __name__=='__main__':
    n=int(sys.argv[1]); I={}
    for l in open('../count/out/r%d'%(n-1)):
        t=l.split()
        if int(t[2])>=3 and t[7]!='0': I[t[6]]=int(t[13])
    R=defaultdict(lambda:[0,0,None,10**9,None])
    for t in trees(n):
        ch,par,dep,arm,h=info(t); m=n
        if len(ch[0])<3 or t=='('+'()'*(n-1)+')': continue
        Y=[y for y in range(1,m) if not ch[y] and par[y]]; lv=[sum(not ch[c] for c in ch[u]) for u in range(m)]
        inner=[y for y in Y if len(ch[par[y]])>1]; tip=[y for y in Y if len(ch[par[y]])==1]
        def leg(y):
            k=1
            while par[y] and len(ch[par[y]])==1: y=par[y]; k+=1
            return k
        rules={'inner leaf if any, else any tip  [legs first, leaves last]':inner or tip,
         '  of these, steps that take an inner leaf':inner,'  of these, steps that take a tip (T legs-only)':[] if inner else tip,
         '  the same with deg v = 3 only':[] if inner or len(ch[0])>3 else tip,
         'tip if any, else inner leaf  [leaves first, tips last]':tip or inner,
         'leaf on the busiest node first off':best(Y,lambda y:lv[par[y]]),
         'leaf on the busiest node; ties: tips first off':best(Y,lambda y:(lv[par[y]],y in tip)),
         'any leaf at distance 4 or more, else the first rule':[y for y in Y if dep[y]>=4] or inner or tip,
         'any leaf at distance 4 or more':[y for y in Y if dep[y]>=4],
         'deepest':best(Y,lambda y:dep[y]),'longest leg':best(Y,leg),'shortest leg':best(Y,lambda y:-leg(y)),
         'any leaf, deg v >= 4':Y if len(ch[0])>3 else []}
        val={y:I[norm(ch,0,y,par[y])] for y in Y}
        for k,ys in rules.items():
            if not ys: continue
            a=min(val[y] for y in ys); r=R[k]; r[0]+=1
            if a==0: r[1]+=1; r[2]=r[2] or t
            if a<r[3]: r[3],r[4]=a,t
    for k,r in R.items(): print('%d | %-62s trees %6d  fails %3d  least %4d  %s'%(n,k,r[0],r[1],r[3],r[4]))
