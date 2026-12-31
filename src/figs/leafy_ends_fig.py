"""Picture for src/blurred/PENDANT.md, part 7. Top: a small real tree (four legs of 3 edges, leaves added at the centre and at all four ends) with an
alpha-labelling (found by a solver, re-checked here; it shows the statement, not the construction). Bottom: the window of 7.4 for w = 27 (window27.json)."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, math, json
from matplotlib.patches import Arc
from ortools.sat.python import cp_model
BLUE,OR,GR,RED,VI='#2a6fbb','#e07b1a','#555','#c0392b','#7b4fa3'
pos={0:(0,0)}; E=[]; n=1; end=[]
def hang(v,dirs):
    global n
    for a in dirs: pos[n]=(pos[v][0]+.9*math.cos(math.radians(a)),pos[v][1]+.9*math.sin(math.radians(a))); E.append((v,n,1)); n+=1
for a in(0,90,180,270):
    prev=0
    for i in(1,2,3): pos[n]=(i*math.cos(math.radians(a)),i*math.sin(math.radians(a))); E.append((prev,n,0)); prev=n; n+=1
    end.append((prev,a))
hang(0,(45,135)); [hang(v,(a-40,a+40)) for v,a in end]
N=len(E); side={0:0}; st=[0]
while st:
    u=st.pop()
    for a,b,_ in E:
        for x,y in((a,b),(b,a)):
            if x==u and y not in side: side[y]=1-side[x]; st.append(y)
s=sum(1 for v in side if side[v]==0); m=cp_model.CpModel()
x={v:m.NewIntVar(0,s-1,'') if side[v]==0 else m.NewIntVar(s,N,'') for v in side}; m.AddAllDifferent(list(x.values())); D=[]
for a,b,_ in E:
    d=m.NewIntVar(1,N,''); lo,hi=(a,b) if side[a]==0 else (b,a); m.Add(d==x[hi]-x[lo]); D.append(d)
m.AddAllDifferent(D); S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=60; S.parameters.num_workers=2; S.parameters.random_seed=2
assert S.Solve(m) in(2,4); X={v:S.Value(x[v]) for v in x}
assert sorted(X.values())==list(range(N+1)) and sorted(abs(X[a]-X[b]) for a,b,_ in E)==list(range(1,N+1))
assert max(X[v] for v in side if side[v]==0)<min(X[v] for v in side if side[v]==1)
fig=plt.figure(figsize=(13,13)); g=fig.add_gridspec(2,2,height_ratios=[1,1.1],width_ratios=[.85,1.15]); a1,a2,a3=fig.add_subplot(g[0,0]),fig.add_subplot(g[0,1]),fig.add_subplot(g[1,:])
new={b for a,b,k in E if k}
c1=lambda v: OR if v in new else RED if v==0 else VI if v in [e for e,_ in end] else BLUE
for a,b,k in E: a1.plot(*zip(pos[a],pos[b]),color=OR if k else BLUE,lw=2.5)
for v in pos: a1.plot(*pos[v],'o',ms=18,color=c1(v),zorder=3); a1.text(*pos[v],str(X[v]),color='w',ha='center',va='center',fontsize=10,zorder=4)
a1.set_aspect('equal'); a1.axis('off'); a1.set_title('1. Four legs; leaves added (orange)\nat the centre and at all four ends',fontsize=14)
for a,b,k in E: u,v=X[a],X[b]; a2.add_patch(Arc(((u+v)/2,0),abs(u-v),abs(u-v)*.9,theta1=0,theta2=180,color=OR if k else BLUE,lw=1.8))
for v in pos: a2.plot(X[v],0,'o',ms=10,color=c1(v),zorder=3); a2.text(X[v],-1.1,str(X[v]),ha='center',fontsize=9)
a2.set_xlim(-1,N+1); a2.set_ylim(-2,N*.5); a2.axis('off'); a2.set_title(f'2. The same tree on the number line: arc lengths 1 to {N}, once each',fontsize=14)
w,q=27,13; J=json.load(open('src/blurred/pendant/window27.json')); W=[w,w-2,w,w]; o=[q,q-1,q]; Dg=[w-1,w-1,w]
for i in range(3): assert sorted(a+b for a,b in J[i])==list(range(o[i],o[i]+Dg[i]))
off=lambda i,p:p+(w-W[i])/2; up=[{} for _ in range(4)]; dn=[{} for _ in range(4)]
for i in range(3):
    for a,b in J[i]: dn[i].setdefault(a,[]).append(b); up[i+1].setdefault(b,[]).append(a)
sp={(0,q):VI,(1,q-1):RED,(2,q):VI}; hot=set()      # edges at the three nodes
for i in range(3):
    for a,b in J[i]:
        c=sp.get((i,a)) or sp.get((i+1,b)); a3.plot([off(i,a),off(i+1,b)],[3-i,2-i],color=c or '#cfcfcf',lw=2.6 if c else 1,zorder=2 if c else 1)
for i in range(4):
    for p in range(W[i]):
        c=sp.get((i,p)); u,d=len(up[i].get(p,[])),len(dn[i].get(p,[])); j=i in(1,2) and not c and(u,d) in((2,0),(0,2))
        assert c or i in(0,3) or u+d==2
        a3.plot(off(i,p),3-i,'s' if j else 'o',ms=14 if c else 9 if j else 7,color=c or('#2f8f6b' if j else GR),zorder=3)
for (i,p),t in {(0,q):'an end with leaves',(1,q-1):'the centre: one edge up, three down',(2,q):'an end with leaves'}.items():
    a3.text(off(i,p),3-i+.13,t,ha='center',fontsize=12,color=sp[i,p],bbox=dict(fc='w',ec='none',alpha=.8,pad=1),zorder=5)
for i in range(3): a3.text(-1,2.5-i,f'{Dg[i]} edges',ha='right',va='center',fontsize=12)
a3.set_xlim(-4.5,w+.5); a3.set_ylim(-.15,3.35); a3.axis('off')
a3.set_title('3. Three such nodes in three rows of numbers, 27 wide. Each stands where its leaves can be slipped in,\nhowever many. Green squares: two paths meet, or one begins',fontsize=14)
fig.tight_layout(); fig.savefig('figures/leafy_ends.png',dpi=120); print(N,X)
