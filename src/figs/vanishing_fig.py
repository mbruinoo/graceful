"""Picture for README 49: the start from many short paths. A real graceful tree of 41 nodes whose longest lengths go to
three short paths laid from both ends by turns; each skipped length is taken by a side edge. The labelling is re-checked."""
import random, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
N=40; g=5; m=3
def start(rng):
    taken=[set(),set()]; f=[0,0]; pos=[]; edges=[]; side=[]; used=set(); prev=None; e=0; jumps=[]; place=-1
    for k in range(m):
        for i in range(g):
            while f[e] in taken[e]: f[e]+=1
            x=(e,f[e]); taken[e].add(f[e]); pos.append((x,k))
            if prev is not None:
                z=prev[1]+x[1]; new=[place+1] if False else list(range(place+1,z if i else z+1))
                if i: edges.append((prev,x,k))
                for j in new:
                    c=[(s,j-s[1]) for s,_ in pos if s not in used and j-s[1]>=0 and all(j-s[1]>u for u in [f[1-s[0]]]) and (j-s[1]) not in taken[1-s[0]]]
                    if not c: return None
                    s,y=rng.choice(c); used.add(s); taken[1-s[0]].add(y); side.append((s,(1-s[0],y)))
                place=z
            else: pass
            prev=x; e=1-e
    return edges,side
num=lambda v: v[1] if v[0]==0 else N-v[1]
def finish(E,rng):
    par=list(range(N+1)); deg=[0]*(N+1)
    def fd(a):
        while par[a]!=a: a=par[a]
        return a
    for a,b in E:
        deg[a]+=1;deg[b]+=1; par[fd(a)]=fd(b)
    L={abs(a-b) for a,b in E}; out=[]
    for l in sorted(set(range(1,N+1))-L,reverse=True):
        c=[(a,a+l) for a in range(N+1-l) if fd(a)!=fd(a+l) and deg[a]<4 and deg[a+l]<4]
        if not c: return None
        a,b=min(rng.sample(c,min(3,len(c))),key=lambda t:deg[t[0]]+deg[t[1]]); out.append((a,b)); par[fd(a)]=fd(b); deg[a]+=1;deg[b]+=1
    return out
rng=random.Random(3)
while 1:
    s=start(rng)
    if not s: continue
    P=[(num(a),num(b),k) for a,b,k in s[0]]; S=[(num(a),num(b)) for a,b in s[1]]
    E=[(a,b) for a,b,_ in P]+S
    if len({abs(a-b) for a,b in E})<len(E): continue
    T=finish(E,rng)
    if T: break
A=E+T
assert sorted(abs(a-b) for a,b in A)==list(range(1,N+1)) and {v for e in A for v in e}==set(range(N+1))
seen={0}; st=[0]
while st:
    v=st.pop()
    for a,b in A:
        for x,y in((a,b),(b,a)):
            if x==v and y not in seen: seen.add(y); st.append(y)
assert len(seen)==N+1
print('paths',P);print('side',S,[abs(a-b) for a,b in S])
col=['#2a6fbb','#2f8f6b','#7b4fa3']; fig,ax=plt.subplots(figsize=(12,6.6))
def arc(a,b,c,w,z): ax.add_patch(Arc(((a+b)/2,0),abs(a-b),abs(a-b)*.8,theta1=0,theta2=180,color=c,lw=w,zorder=z))
for a,b in T: arc(a,b,'#cfcfcf',1,1)
for a,b,k in P: arc(a,b,col[k],2.2,3)
for a,b in S: arc(a,b,'#e07b1a',2.6,4)
c={}
for a,b,k in P: c[a]=c[b]=col[k]
for a,b in S:
    for v in(a,b): c.setdefault(v,'#e07b1a')
for v in range(N+1): ax.plot(v,0,'o',ms=11,color=c.get(v,'#9a9a9a'),zorder=5); ax.text(v,-1.3,str(v),ha='center',fontsize=9)
tl=', '.join(str(abs(a-b)) for a,b in sorted(S,key=lambda e:-abs(e[0]-e[1])))
ax.text(20,18.6,'A graceful tree of 41 nodes; the longest lengths go to three short paths',ha='center',fontsize=14)
ax.text(20,17.3,'blue, green, purple: the paths, laid from both ends by turns     grey: the rest of the tree',ha='center',fontsize=11)
ax.text(20,16.3,f'orange: side edges, which take the lengths the paths skip ({tl})',ha='center',fontsize=11,color='#b85c00')
ax.set_xlim(-1,41); ax.set_ylim(-2.2,19.6); ax.axis('off'); fig.savefig('figures/vanishing.png',dpi=150,bbox_inches='tight')
