# targetgif.py : left = the target shape (no labels); right = the same shape being built leaf by leaf with labels;
# bottom = the bracket picture.  Build = two-pointer walk (../recipe.py).  Each frame re-checked from the definition.
import sys, math; sys.path.insert(0,'..')
import recipe
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from PIL import Image
import io
sizes=[int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else [4,1,6,2,3,5,2,3,3]
out=sys.argv[2] if len(sys.argv)>2 else 'target_build40.gif'
beta=1
lab,E,leaves=recipe.simulate(sizes,beta)
nb=sorted([v for v in lab if ('c',v) in E],key=lambda v:lab[v])
order=['c']+nb+leaves
kids={v:[b for a,b in E if a==v] for v in nb}
# radial layout: sectors weighted by leaf count, arms shuffled deterministically so the shape does not show the labels
arr=sorted(nb,key=lambda v:(hash(str(v))%97, str(v)))
wts=[max(len(kids[v]),1)+0.8 for v in arr]; tot=sum(wts); pos={'c':(0,0)}; ang=math.pi/2
for v,w in zip(arr,wts):
    span=2*math.pi*w/tot; mid=ang+span/2
    pos[v]=(1.0*math.cos(mid),1.0*math.sin(mid))
    ks=kids[v]; n=len(ks)
    for j,k in enumerate(ks):
        a=mid+(j-(n-1)/2)*min(span*0.8/max(n,1),0.32)
        pos[k]=(1.85*math.cos(a),1.85*math.sin(a))
    ang+=span
BLUE,RED,YEL,GH='#30638e','#d1495b','#edae49','#c9ced6'
def ghost(ax,alpha=1.0):
    for a,b in E: ax.plot([pos[a][0],pos[b][0]],[pos[a][1],pos[b][1]],color=GH,lw=1.2,zorder=0,alpha=alpha)
    for v in pos: ax.plot(*pos[v],'o',color=GH,ms=11,zorder=0,alpha=alpha)
frames=[]; M=len(E)
for step in range(2,len(order)+1):
    present=order[:step]; new=present[-1] if step>2 else None
    rank={v:i for i,v in enumerate(sorted(present,key=lambda v:lab[v]))}
    edges=[(a,b) for a,b in E if a in rank and b in rank]; mm=len(edges)
    assert sorted(abs(rank[a]-rank[b]) for a,b in edges)==list(range(1,mm+1)), step
    fig=plt.figure(figsize=(12,10)); fig.patch.set_facecolor('white')
    axL=fig.add_axes([0.02,0.47,0.46,0.46]); axR=fig.add_axes([0.52,0.47,0.46,0.46]); axB=fig.add_axes([0.04,0.02,0.92,0.42])
    for ax in (axL,axR): ax.set_xlim(-2.15,2.15); ax.set_ylim(-2.15,2.15); ax.set_aspect('equal'); ax.axis('off')
    ghost(axL); axL.set_title(f"the target shape: {M+1} vertices, no labels yet",fontsize=12,color='#555')
    ghost(axR,0.55)
    for a,b in edges:
        isnew=new in (a,b); axR.plot([pos[a][0],pos[b][0]],[pos[a][1],pos[b][1]],color=RED if isnew else BLUE,lw=2.8 if isnew else 1.2,zorder=1)
    for v,l in rank.items():
        c=RED if v==new else (YEL if v=='c' else BLUE)
        axR.plot(*pos[v],'o',color=c,ms=14,zorder=2); axR.text(*pos[v],str(l),ha='center',va='center',fontsize=7,color='white',zorder=3,fontweight='bold')
    axR.set_title(f"built so far: {mm+1} of {M+1} vertices, graceful at this step",fontsize=12)
    axB.set_xlim(-1,M+1); axB.set_ylim(-2.4,M/2+1); axB.set_aspect('equal'); axB.axis('off')
    axB.plot([0,mm],[0,0],color='#999',lw=1)
    for a,b in edges:
        u,v=sorted((rank[a],rank[b])); isnew=new in (a,b)
        axB.add_patch(Arc(((u+v)/2,0),v-u,v-u,theta1=0,theta2=180,color=RED if isnew else BLUE,lw=2.8 if isnew else 1.0))
    for v,l in rank.items():
        c=RED if v==new else (YEL if v=='c' else BLUE)
        axB.plot(l,0,'o',color=c,ms=6.5); axB.text(l,-1.4,str(l),ha='center',va='center',fontsize=6.5)
    axB.text(M/2,M/2+0.2,f"brackets: lengths 1..{mm}, each used exactly once",ha='center',fontsize=10.5,color='#444')
    buf=io.BytesIO(); fig.savefig(buf,dpi=75); plt.close(fig); buf.seek(0); frames.append(Image.open(buf).convert('P',palette=Image.ADAPTIVE))
dur=[1800]+[520]*(len(frames)-2)+[5000]
frames[0].save(out,save_all=True,append_images=frames[1:],duration=dur,loop=0)
frames[-1].save('last.png'); frames[len(frames)*2//3].save('mid.png')
print(len(order),'vertices,',len(frames),'frames')
