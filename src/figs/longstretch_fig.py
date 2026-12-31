"""Picture for Theorem 11 (notes/proofs/spread_B.md): a small tree, every edge replaced by a path of 4 edges, and an
alpha-labelling of the result (found by a solver, needs ortools; re-checked here). It illustrates the statement, not the construction."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, math
from matplotlib.patches import Arc
from ortools.sat.python import cp_model
l=4; H=[(0,1),(0,2),(0,3),(0,4),(0,5),(5,6),(5,7)]
P={0:(0,0),1:(-1,.75),2:(-1.15,-.35),3:(-.1,-1.1),4:(.15,1.1),5:(1.2,0),6:(2,.85),7:(2,-.85)}
C=['#2a6fbb','#2f8f6b','#7b4fa3','#c0392b','#e07b1a','#0b8a9c','#8a6d1a']
pos=dict(P); E=[]; col={}; n=8
for k,(a,b) in enumerate(H):
    prev=a
    for i in range(1,l+1):
        if i<l:
            v=n; n+=1; t=i/l; w=.09*(-1)**i
            dx,dy=P[b][0]-P[a][0],P[b][1]-P[a][1]; d=math.hypot(dx,dy)
            pos[v]=(P[a][0]+t*dx-w*dy/d,P[a][1]+t*dy+w*dx/d); col[v]=C[k]
        else: v=b
        E.append((prev,v,k)); prev=v
N=len(E); side={0:0}; st=[0]
while st:
    u=st.pop()
    for a,b,_ in E:
        for x,y in((a,b),(b,a)):
            if x==u and y not in side: side[y]=1-side[x]; st.append(y)
def solve(fl):
    m=cp_model.CpModel(); A=[v for v in side if side[v]==fl]; s=len(A)
    x={v:(m.NewIntVar(0,s-1,'') if side[v]==fl else m.NewIntVar(s,N,'')) for v in side}
    m.AddAllDifferent(list(x.values())); D=[]
    for a,b,_ in E:
        d=m.NewIntVar(1,N,''); lo,hi=(a,b) if side[a]==fl else (b,a); m.Add(d==x[hi]-x[lo]); D.append(d)
    m.AddAllDifferent(D); S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=45; S.parameters.num_workers=8; S.parameters.random_seed=1
    return {v:S.Value(x[v]) for v in x} if S.Solve(m) in(2,4) else None
X=solve(0) or solve(1); assert X
assert sorted(X.values())==list(range(N+1)) and sorted(abs(X[a]-X[b]) for a,b,_ in E)==list(range(1,N+1))
fig=plt.figure(figsize=(12.5,9.6)); g=fig.add_gridspec(2,2,height_ratios=[1,.95],width_ratios=[.62,1])
a0,a1,a2=fig.add_subplot(g[0,0]),fig.add_subplot(g[0,1]),fig.add_subplot(g[1,:])
for k,(a,b) in enumerate(H): a0.plot(*zip(P[a],P[b]),color=C[k],lw=3)
for v in P: a0.plot(*P[v],'o',ms=13,color='#444',zorder=3)
a0.set_title('1. Take any tree',fontsize=14)
for a,b,k in E: a1.plot(*zip(pos[a],pos[b]),color=C[k],lw=2)
for v in side:
    a1.plot(*pos[v],'o',ms=17,color=col.get(v,'#444'),zorder=3); a1.text(*pos[v],str(X[v]),color='w',ha='center',va='center',fontsize=9,zorder=4)
a1.set_title(f'2. Replace each edge by a path (here {l} edges): a graceful labelling',fontsize=14)
for a in(a0,a1): a.set_aspect('equal'); a.axis('off')
for a,b,k in E:
    u,v=X[a],X[b]; a2.add_patch(Arc(((u+v)/2,0),abs(u-v),abs(u-v)*.72,theta1=0,theta2=180,color=C[k],lw=2))
for v in side: a2.plot(X[v],0,'o',ms=13,color=col.get(v,'#444'),zorder=3); a2.text(X[v],-1.25,str(X[v]),ha='center',fontsize=10)
a2.set_xlim(-1,N+1); a2.set_ylim(-2,N*.37); a2.axis('off'); a2.set_title(f'3. The same tree on the number line: arc lengths 1 to {N}, once each',fontsize=14)
fig.tight_layout(); fig.savefig('figures/longstretch.png',dpi=140); print(N,X)
