# figures/long_arms5_three.png : LONG_ARMS_5.md. Three rough labellings of three equal stretches, the far end of the
# blue one asked at positions 0.2, 0.5, 0.8. Uses the block orders in src/lobster/longarms5/c25.json.
# Run from the repository root.
import json,numpy as np,matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from scipy.optimize import linprog
D=json.load(open('src/lobster/longarms5/c25.json'))
src=open('src/lobster/longarms5/cover.py').read()
body=src[src.index('def feasible'):src.index('def search')].replace('return r.status==0','return r.x if r.status==0 else None')
EDGES=[(0,0,1,0),(1,1,2,0),(0,0,3,0),(3,1,4,0),(0,0,5,0),(5,1,6,0)]
env={'np':np,'linprog':linprog,'EDGES':EDGES,'MARG':0.08,'MU':0.004,'REND':0.03};exec(body,env)
col={0:'black',1:'#1f6fd0',2:'#e8801a',3:'#3a9d4a'}
fig,axs=plt.subplots(3,1,figsize=(11,7))
for ax,t in zip(axs,[0.2,0.5,0.8]):
    pt=(1/3,1/3,t)
    for T in D['types']:
        x=env['feasible'](T,pt)
        if x is not None: break
    order,lev,rig,top=T;ln=x[:6];lo={};p=0
    for b in order: lo[b]=p;p+=ln[b-1] if b else 0
    size=lambda b: ln[b-1] if b else 0
    for b in order:
        if b==0: ax.plot(lo[0],0,'o',ms=11,color='black',zorder=3); continue
        k=(b-1)//2+1
        ax.add_patch(plt.Rectangle((lo[b],-.035),size(b),.07,fc=col[k],alpha=.85,ec='white'))
        ax.text(lo[b]+size(b)/2,-.085,['s','a','b'][k-1]+str((b-1)%2+1),ha='center',fontsize=9,color=col[k])
    pos={b:i for i,b in enumerate(order)}
    for e,(u,ue,v,ve) in enumerate(EDGES):
        if pos[u]>pos[v]: u,v=v,u
        bd=lo[order[lev[e]]]+size(order[lev[e]]); h=x[6+e]
        if h>1e-6: ax.add_patch(Arc((bd,.035),2*h,min(2*h,.5),theta1=0,theta2=180,color='#444',lw=1))
        ax.plot([bd],[-.035],'|',ms=10,color='black')
    ax.plot(t,.035,'v',ms=12,color='#c00',zorder=4); ax.text(t,.1,'asked end of s: %.1f'%t,color='#c00',ha='center',fontsize=9)
    ax.set_xlim(-.02,1.02);ax.set_ylim(-.13,.3);ax.axis('off')
axs[0].set_title('Three stretches (s, a, b) at one node (black dot), each cut in two; arcs are the cut edges, each centred on its own boundary',fontsize=10)
plt.tight_layout();plt.savefig('figures/long_arms5_three.png',dpi=170)
