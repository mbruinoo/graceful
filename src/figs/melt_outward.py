"""Where nodes land when a labelling is frozen again and again. python3 src/figs/melt_outward.py  (needs /tmp/melt from src/compress/melt.cpp)"""
import subprocess,random,matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, networkx as nx
from matplotlib.patches import Arc
T="0-1 1-2 2-3 3-4 4-5 5-6 6-7 2-8 2-9 2-10 10-11 4-12 12-13 13-14 13-15 13-16 5-17 17-18 6-19 19-20 20-21 20-22 7-23"
o=subprocess.run(['/tmp/melt',T,'3000','4000'],capture_output=True,text=True).stdout.splitlines(); y=[float(l.split()[6]) for l in o[1:]]
P={i:(i*1.25,0) for i in range(8)}; P.update({8:(2.0,1.1),9:(3.0,1.1),10:(2.5,-1.1),11:(2.5,-2.2),12:(5,-1.1),13:(5,-2.2),14:(4,-3.1),15:(5,-3.3),16:(6,-3.1),17:(6.25,1.1),18:(6.25,2.2),19:(7.5,-1.1),20:(7.5,-2.2),21:(7,-3.2),22:(8,-3.2),23:(10,0)})
E=[tuple(map(int,e.split('-'))) for e in T.split()]; N=23
# one graceful labelling, found by the same freezing, re-checked here
r=random.Random(3); import math
def freeze():
    x=list(range(24)); r.shuffle(x); en=lambda:N-len({abs(x[a]-x[b]) for a,b in E}); e=en()
    for t in range(60000):
        if not e: return x
        a,b=r.sample(range(24),2); x[a],x[b]=x[b],x[a]; f=en()
        if f<=e or r.random()<math.exp((e-f)/(1.5*(.08)**(t/60000))): e=f
        else: x[a],x[b]=x[b],x[a]
x=None
while x is None: x=freeze()
assert sorted(x)==list(range(24)) and {abs(x[a]-x[b]) for a,b in E}==set(range(1,24))
cm=plt.cm.YlOrRd; col=lambda v:cm((y[v]-.3)/.6); fig,(p,q)=plt.subplots(2,1,figsize=(11,9.6),dpi=105,gridspec_kw=dict(height_ratios=[1.15,1]))
for a,b in E: p.plot(*zip(P[a],P[b]),color='#999',lw=2,zorder=1)
for v in range(24): p.scatter(*P[v],s=720,color=col(v),edgecolor='black',zorder=2); p.text(*P[v],'%.2f'%y[v],ha='center',va='center',fontsize=10,color='white' if y[v]>.68 else 'black',zorder=3)
p.set_aspect('equal'); p.axis('off'); p.set_title('How far out each node lands on average: 0 = middle of the number line, 1 = an end',fontsize=13)
for a,b in E: l=abs(x[a]-x[b]); q.add_patch(Arc(((x[a]+x[b])/2,0),l,l*.75,theta1=0,theta2=180,color='#999',lw=1.4))
for v in range(24): q.scatter(x[v],0,s=330,color=col(v),edgecolor='black',zorder=3); q.text(x[v],0,str(x[v]),ha='center',va='center',fontsize=10,color='white' if y[v]>.68 else 'black',zorder=4)
q.set_xlim(-.8,23.8); q.set_ylim(-1,9.2); q.set_aspect('equal'); q.axis('off'); q.set_title('One graceful labelling of the same tree, same colours: the dark nodes sit near the ends',fontsize=13)
p.set_ylim(-4,2.9); p.set_xlim(-.7,10.7); fig.savefig('figures/melt_outward.png',bbox_inches='tight'); print({v:x[v] for v in (2,3,4,5,13)})
