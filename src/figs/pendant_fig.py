"""Picture for src/blurred/PENDANT.md. Top: a small real tree (spider with three legs of 4 edges, then leaves added at three nodes) with an
alpha-labelling (found by a solver, re-checked here; it illustrates the statement, not the construction). Bottom: the odd row for w = 27."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, math
from matplotlib.patches import Arc
from ortools.sat.python import cp_model
BLUE,OR,GR='#2a6fbb','#e07b1a','#444'
pos={0:(0,0)}; E=[]; n=1; leg=[]
for a in(90,215,325):
    prev=0; L=[]
    for i in range(1,5): pos[n]=(i*math.cos(math.radians(a)),i*math.sin(math.radians(a))); E.append((prev,n,0)); prev=n; L.append(n); n+=1
    leg.append(L)
def hang(v,c,dirs):
    global n
    for a in dirs: pos[n]=(pos[v][0]+.95*math.cos(math.radians(a)),pos[v][1]+.95*math.sin(math.radians(a))); E.append((v,n,1)); n+=1
hang(0,5,(0,28,152,180,270)); hang(leg[0][1],2,(0,180)); hang(leg[2][3],3,(275,325,15))
N=len(E); side={0:0}; st=[0]
while st:
    u=st.pop()
    for a,b,_ in E:
        for x,y in((a,b),(b,a)):
            if x==u and y not in side: side[y]=1-side[x]; st.append(y)
A=[v for v in side if side[v]==0]; s=len(A); m=cp_model.CpModel()
x={v:m.NewIntVar(0,s-1,'') if side[v]==0 else m.NewIntVar(s,N,'') for v in side}; m.AddAllDifferent(list(x.values())); D=[]
for a,b,_ in E:
    d=m.NewIntVar(1,N,''); lo,hi=(a,b) if side[a]==0 else (b,a); m.Add(d==x[hi]-x[lo]); D.append(d)
m.AddAllDifferent(D); S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=60; S.parameters.num_workers=2; S.parameters.random_seed=2
assert S.Solve(m) in(2,4); X={v:S.Value(x[v]) for v in x}
assert sorted(X.values())==list(range(N+1)) and sorted(abs(X[a]-X[b]) for a,b,_ in E)==list(range(1,N+1))
assert max(X[v] for v in side if side[v]==0)<min(X[v] for v in side if side[v]==1)
fig=plt.figure(figsize=(13,12)); g=fig.add_gridspec(2,2,height_ratios=[1.05,1],width_ratios=[.8,1.2]); a1,a2,a3=fig.add_subplot(g[0,0]),fig.add_subplot(g[0,1]),fig.add_subplot(g[1,:])
new={b for a,b,k in E if k}
for a,b,k in E: a1.plot(*zip(pos[a],pos[b]),color=OR if k else BLUE,lw=2.5)
for v in pos: a1.plot(*pos[v],'o',ms=18,color=OR if v in new else BLUE,zorder=3); a1.text(*pos[v],str(X[v]),color='w',ha='center',va='center',fontsize=10,zorder=4)
a1.set_aspect('equal'); a1.axis('off'); a1.set_title('1. A tree with long stretches (blue);\nany number of leaves added (orange)',fontsize=14)
for a,b,k in E: u,v=X[a],X[b]; a2.add_patch(Arc(((u+v)/2,0),abs(u-v),abs(u-v)*.9,theta1=0,theta2=180,color=OR if k else BLUE,lw=1.8))
for v in pos: a2.plot(X[v],0,'o',ms=10,color=OR if v in new else BLUE,zorder=3); a2.text(X[v],-1.1,str(X[v]),ha='center',fontsize=9)
a2.set_xlim(-1,N+1); a2.set_ylim(-2,N*.5); a2.axis('off'); a2.set_title(f'2. The same tree on the number line: arc lengths 1 to {N}, once each',fontsize=14)
# odd row, w = 27, three pendant leaves
w,q,O,F=27,13,3,10; P=lambda p:sum(((p//3**j)%3+1)%3*3**j for j in range(3)); c=3; f=c-1; ch={O:1+F,0:1+F+2*O,2*F+O:1+2*F,F+2*O:1+q}
e1=[(q,i,'p') for i in range(f)]+[(q,f,'v'),(q,f+1+2*O,'p')]+[(p,f+ch.get(p,1+P(p)),'c' if p in ch else ('v' if p==q else 'b')) for p in range(w) if p!=2*O]
e2=[(f,F,'c')]+[(f+1+u,P(u),'b') for u in range(w) if u!=2*O]
assert sorted([a+b for a,b,_ in e1]+[w+a+b for a,b,_ in e2])==list(range(q,q+2*w+c))
col={'p':OR,'v':'#c0392b','c':'#2f8f6b','b':'#c9c9c9'}
for a,b,k in e1: a3.plot([a,b-1],[2,1],color=col[k],lw=1 if k=='b' else 2.4,zorder=1 if k=='b' else 2)
for a,b,k in e2: a3.plot([a-1,b],[1,0],color=col[k],lw=1 if k=='b' else 2.4,zorder=1 if k=='b' else 2)
pend={b for a,b,k in e1 if k=='p'}
for p in range(w): a3.plot(p,2,'o',ms=13 if p==q else 8,color='#c0392b' if p==q else ('#7b4fa3' if p==2*O else GR),zorder=3); a3.plot(p,0,'o',ms=8,color=GR,zorder=3)
for t in range(w+c): a3.plot(t-1,1,'o',ms=8,color=OR if t in pend else GR,zorder=3)
a3.text(q,2.14,'the branch node',ha='center',color='#c0392b',fontsize=12); a3.text(2*O,2.14,'the single leaf of its side',ha='center',color='#7b4fa3',fontsize=12)
a3.text(-3.2,1,'its new\nleaves:\norange',va='center',ha='center',color=OR,fontsize=12); a3.set_xlim(-4.5,w+2); a3.set_ylim(-.15,2.35); a3.axis('off')
a3.set_title('3. The new row (27 numbers wide): only the coloured edges differ from the usual pattern',fontsize=14)
fig.tight_layout(); fig.savefig('figures/pendant.png',dpi=130); print(N,X)
