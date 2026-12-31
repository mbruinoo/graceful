"""figures/path_finish.png and check for PATHLIKE.md section 4: the exact finish with nodes that have two neighbours.
A missing node between neighbours on c-h and c+h put on number y uses the lengths r-h and r+h, r=|y-c|.  With r mod 4h in [0,2h) all pairs are disjoint and fill the lengths.
Check 1: the pairs tile.  Check 2: random sets (centres, numbers, r) of equal size and even sum: how often is there an exact matching (search)?  Expected before the first run: nearly always from about 12 on. Wrong: with n=120, 6 to 20 waiting: 0 of 160, then 4 of 40; there are too few combinations.  So compared with ordinary leaves at the same sizes.
Picture: a real graceful tree in which 4 such nodes are placed last, and a second way to place them if there is one."""
import random,time,sys;import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.patches import Arc
import networkx as nx
good=lambda r,h:r>h and (r%(4*h))<2*h
for h in range(1,8):
    S=[x for r in range(4*h,4000) if (r%(4*h))<2*h for x in(r-h,r+h)];assert len(S)==len(set(S)) and set(range(3*h,3900))<=set(S) and min(S)==3*h
print('pairs {r-h,r+h} tile all lengths from 3h on (r>=4h), h=1..7: yes')
def match(A,Y,D,cap=200000):
    A=list(A);Y=set(Y);D=set(D);out=[];cnt=[0]
    def rec(A):
        cnt[0]+=1
        if cnt[0]>cap: raise TimeoutError
        if not A:return True
        best=None
        for i,a in enumerate(A):
            o=[y for y in Y if abs(a-y) in D]
            if best is None or len(o)<len(best[1]): best=(i,o)
            if not o:return False
        for r in D:
            if not any(a+r in Y or a-r in Y for a in A): return False
        i,o=best;a=A[i]
        for y in o:
            Y.discard(y);D.discard(abs(a-y));out.append((a,y))
            if rec(A[:i]+A[i+1:]):return True
            out.pop();Y.add(y);D.add(abs(a-y))
        return False
    return out if rec(A) else None
from math import lgamma,log,exp
R=random.Random(1);h=2
for n,k in((60,8),(60,12),(60,14),(90,14),(90,18),(90,22)):
    for name,L in(('two neighbours',[r for r in range(1,n//2) if good(r,h)]),('leaves (control)',list(range(1,n//2)))):
        ok=no=un=0;t=time.time()
        if len(L)<k: continue
        while ok+no+un<40 and time.time()-t<8:
            A=R.sample(range(h,n-h),k);Y=R.sample(range(n),k);D=R.sample(L,k)
            if (sum(A)+sum(Y)+sum(D))%2: continue
            try: r=match(A,Y,D,20000)
            except TimeoutError: un+=1;continue
            if r: ok+=1;assert sorted(y for _,y in r)==sorted(Y) and sorted(abs(a-y) for a,y in r)==sorted(D)
            else: no+=1
        print('n=%d, %d waiting, %s: exact finish %d, none %d, undecided %d'%(n,k,name,ok,no,un),flush=True)
# picture
N=35
def go(seed):
    Q=random.Random(seed);G=nx.Graph();G.add_nodes_from(range(N+1));C=nx.utils.UnionFind(G)
    for l in range(N,0,-1):
        O=[(x,x+l) for x in range(N+1-l) if C[x]!=C[x+l] and G.degree(x)<3 and G.degree(x+l)<3]
        if not O:return None
        O.sort(key=lambda e:abs(e[0]-(N-e[1]))*.3+(G.degree(e[0])==2)*2+(G.degree(e[1])==2)*2+Q.random()*3);G.add_edge(*O[0]);C.union(*O[0])
    return G
best=None;t=time.time();s=0
while time.time()-t<70:
    s+=1;G=go(s)
    if G is None:continue
    for h in(1,2,3):
        M=[]
        for y in sorted(G):
            if G.degree(y)==2:
                x,z=sorted(G[y])
                if z-x==2*h and good(abs(y-(x+z)//2),h) and not any(m in(x,z) or y in(p,q) for m,p,q in M): M.append((y,x,z))
        L=sum(d==1 for _,d in G.degree());key=(min(len(M),4),-L)
        if best is None or key>best[0]: best=(key,G,h,M[:4],s)
key,G,h,M,s=best;print('picture: seed',s,'h',h,'placed last (number; neighbours; lengths)',[(y,(x,z),tuple(sorted((abs(y-x),abs(y-z))))) for y,x,z in M],'leaves',-key[1])
assert nx.is_tree(G) and sorted(abs(a-b) for a,b in G.edges())==list(range(1,N+1))
g,o='#8fa9bd','#d9822b';last={y for y,_,_ in M};fig,(u,w)=plt.subplots(1,2,figsize=(15,6),gridspec_kw={'width_ratios':[1,1.35]});pos=nx.kamada_kawai_layout(G)
for a,b in G.edges():
    k=a in last or b in last;c=o if k else g;u.plot([pos[a][0],pos[b][0]],[pos[a][1],pos[b][1]],color=c,lw=2.8 if k else 1.8,zorder=1);l=abs(a-b);w.add_patch(Arc(((a+b)/2,0),l,l*.9,theta1=0,theta2=180,color=c,lw=2.4 if k else 1.3,zorder=3 if k else 1))
for x in G: c=o if x in last else '#4a6b85';u.scatter(*pos[x],s=190,color=c,zorder=2);u.text(*pos[x],str(x),ha='center',va='center',color='w',fontsize=7.5,zorder=3);w.scatter(x,0,s=28,color=c,zorder=4);w.text(x,-1.4,str(x),ha='center',fontsize=7)
w.set_xlim(-1,N+1);w.set_ylim(-2.5,N*.46+1);[z.axis('off') for z in(u,w)]
u.set_title('A graceful tree of %d nodes; orange nodes are placed last'%(N+1),fontsize=12);w.set_title('Its linear diagram: the two neighbours of each orange node are %d apart,\nso its two lengths are %d apart'%(2*h,2*h),fontsize=12)
plt.tight_layout();plt.savefig('figures/path_finish.png',dpi=140)
