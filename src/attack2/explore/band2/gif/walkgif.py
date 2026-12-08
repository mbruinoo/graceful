# walkgif.py : animate the two-pointer walk (../recipe.py) building a 40-vertex tree with unequal arms.
# Every frame is re-checked from the definition: bracket lengths 1..m each used once.
import sys; sys.path.insert(0,'..')
import recipe
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from PIL import Image
import io
sizes=[5,2,4,1,3,6,2,3,3]; beta=1
lab,E,leaves=recipe.simulate(sizes,beta)
nb=sorted([v for v in lab if ('c',v) in E],key=lambda v:lab[v])
order=['c']+nb+leaves                     # star by top insertions, then the walk
par={b:a for a,b in E}
# tree layout
pos={'c':None}; x=0.0; armv=[v for v in nb if any(a==v for a,b in E)]; lone=[v for v in nb if v not in armv]
for a in armv:
    kids=[b for (p,b) in E if p==a]; w=max(len(kids),1)*0.62
    for j,k in enumerate(kids): pos[k]=(x+0.31+0.62*j,0.0)
    pos[a]=(x+w/2,1.0); x+=w+0.35
for v in lone: pos[v]=(x+0.3,1.0); x+=0.9
W=x; pos['c']=(W/2,2.1)
frames=[]
for step in range(2,len(order)+1):
    present=order[:step]; new=present[-1] if step>2 else None
    rank={v:i for i,v in enumerate(sorted(present,key=lambda v:lab[v]))}
    edges=[(a,b) for a,b in E if a in rank and b in rank]; mm=len(edges)
    assert sorted(abs(rank[a]-rank[b]) for a,b in edges)==list(range(1,mm+1)), step
    fig,(ax1,ax2)=plt.subplots(2,1,figsize=(11,9.2),gridspec_kw={'height_ratios':[1.5,1]}); fig.patch.set_facecolor('white')
    M=len(E); ax1.set_xlim(-1,M+1); ax1.set_ylim(-2.2,M/2+1.5); ax1.axis('off'); ax1.set_aspect('equal')
    ax1.plot([0,mm],[0,0],color='#999',lw=1)
    for a,b in edges:
        u,v=sorted((rank[a],rank[b])); isnew=new in (a,b)
        ax1.add_patch(Arc(((u+v)/2,0),v-u,v-u,theta1=0,theta2=180,color='#d1495b' if isnew else '#30638e',lw=2.8 if isnew else 1.0))
    for v,l in rank.items():
        c='#d1495b' if v==new else ('#edae49' if v=='c' else '#30638e')
        ax1.plot(l,0,'o',color=c,ms=6.5); ax1.text(l,-1.3,str(l),ha='center',va='center',fontsize=6.5)
    ax1.set_title(f"step {step-1} of {len(order)-1}:  {mm+1} vertices, bracket lengths 1..{mm} each used once",fontsize=12)
    ax2.set_xlim(-0.3,W+0.3); ax2.set_ylim(-0.5,2.5); ax2.axis('off')
    for a,b in edges:
        isnew=new in (a,b)
        ax2.plot([pos[a][0],pos[b][0]],[pos[a][1],pos[b][1]],color='#d1495b' if isnew else '#30638e',lw=2.8 if isnew else 1.0,zorder=1)
    for v,l in rank.items():
        c='#d1495b' if v==new else ('#edae49' if v=='c' else '#30638e')
        ax2.plot(*pos[v],'o',color=c,ms=15,zorder=2); ax2.text(*pos[v],str(l),ha='center',va='center',fontsize=7,color='white',zorder=3,fontweight='bold')
    ax2.text(-0.2,2.42,"the same tree with the same labels (yellow = centre, always 0; red = leaf just added)",fontsize=9.5,color='#444')
    buf=io.BytesIO(); fig.savefig(buf,dpi=80); plt.close(fig); buf.seek(0); frames.append(Image.open(buf).convert('P',palette=Image.ADAPTIVE))
dur=[550]*len(frames); dur[-1]=4000
frames[0].save('build_unequal40.gif',save_all=True,append_images=frames[1:],duration=dur,loop=0)
frames[-1].save('last.png'); frames[len(frames)//2].save('mid.png')
print(len(order),'vertices,',len(frames),'frames')
