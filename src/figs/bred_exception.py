"""figures/bred_exception.png: the smallest tree the bred rule misses (14 nodes), labelled with one move outside the rule.
python3 src/figs/bred_exception.py"""
import sys; sys.path.insert(0,'src/compress'); sys.setrecursionlimit(10000)
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from check_miss import moves,longest
E=[(0,1),(0,7),(0,12),(1,2),(1,3),(1,4),(1,5),(1,6),(7,8),(7,9),(7,10),(7,11),(12,13)]
n=14
g=[[] for _ in range(n)]
for a,b in E: g[a].append(b); g[b].append(a)
def solve():
    for s in range(n):
        par={s:None}; order=[s]
        for v in order:
            for w in g[v]:
                if w!=par[v]: par[w]=v; order.append(w)
        below={v:1 for v in order}
        for v in order[:0:-1]: below[par[v]]+=below[v]
        dead=set()
        def go(x,left,free,H):
            if len(x)==n: return x,H,s,par
            k=(free,tuple(sorted(x.items())))
            if k in dead: return None
            ruled=moves(g,n,x,left,below,par)
            for m in ruled+([m for m in longest(g,n,x,left,par) if m not in ruled] if free else []):
                v,y,l=m; x[v]=y; left.remove(l); o=m not in ruled
                r=go(x,left,free-o,H+[(v,l,o)])
                if r: return r
                del x[v]; left.add(l)
            dead.add(k)
        r=go({s:0},set(range(1,n)),1,[])
        if r: return r
x,H,s,par=solve()
fig,a=plt.subplots(figsize=(11,4.6),dpi=200)
for k,(v,l,o) in enumerate(H):
    u,w=sorted((x[v],x[par[v]])); c='#d97706' if o else '#1f6fb2'
    a.add_patch(Arc(((u+w)/2,0),w-u,(w-u)*.75,theta1=0,theta2=180,color=c,lw=3 if o else 1.6))
    a.text((u+w)/2,(w-u)*.375+.05,str(l),ha='center',va='bottom',color=c,fontsize=9)
deg={x[v]:len(g[v]) for v in range(n)}
for i in range(n):
    a.plot(i,0,'o',ms=6 if deg[i]<3 else 11,color='black' if i!=0 else '#15803d'); a.text(i,-.35,str(i),ha='center',va='top')
a.set_xlim(-.5,13.5); a.set_ylim(-1,5.4); a.axis('off')
a.set_title('A node joined to a star with 5 leaves, a star with 4 leaves and a leg of 2 nodes. Green: the start. Large dots: 3 or more neighbours.\nOrange: the one move outside the rule; all others (blue) obey it.',fontsize=10)
fig.tight_layout(); fig.savefig('figures/bred_exception.png')
print([(l,o) for v,l,o in H])
