# buildgif.py : animate the leaf-by-leaf build of F(1,2,5) (centre, one centre leaf, five arms of two leaves)
# from the band recipe in ../PROOF.txt.  The build order is found by peeling removable leaves (definition only).
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from PIL import Image
import io
E=[(0,1),(0,2),(0,13),(0,14),(0,15),(0,16),(15,3),(14,4),(13,5),(2,6),(1,7),(15,8),(14,9),(13,10),(2,11),(1,12)]
m=len(E)
assert sorted(abs(a-b) for a,b in E)==list(range(1,m+1))
# peel: state = dict id->label, edges in ids
lab={v:v for v in range(m+1)}; edges=list(E); order=[]
def removable(v):
    inc=[e for e in edges if v in e]
    if len(inc)!=1: return False
    r=abs(lab[inc[0][0]]-lab[inc[0][1]])
    for e in edges:
        if e is inc[0]: continue
        a,b=sorted((lab[e[0]],lab[e[1]]))
        if (a<lab[v]<b)!=(b-a>r): return False
    return True
states=[(dict(lab),list(edges),None)]
while len(edges)>1:
    cand=[v for v in lab if removable(v)]
    # prefer band leaves (not neighbours of the centre), highest label first, so the build shows the star first
    cand.sort(key=lambda v:(not any((0 in e) for e in edges if v in e), -lab[v]))
    v=cand[-1] if not any(not any((0 in e) for e in edges if x in e) for x in cand) else [x for x in cand if not any((0 in e) for e in edges if x in e)][0]
    e=[e for e in edges if v in e][0]; edges.remove(e); lv=lab.pop(v)
    for u in lab:
        if lab[u]>lv: lab[u]-=1
    ls=sorted(abs(lab[a]-lab[b]) for a,b in edges); assert ls==list(range(1,len(edges)+1))
    states.append((dict(lab),list(edges),None)); order.append(v)
states=states[::-1]; added=[None]+order[::-1]
# fixed tree layout by vertex id
arms=[1,2,13,14,15]; pos={0:(4.0,2.0),16:(8.8,1.0)}
for i,a in enumerate(arms):
    pos[a]=(0.7+1.65*i,1.0)
    kids=[y if x==a else x for x,y in E if a in (x,y) and 0 not in (x,y)]
    for j,k in enumerate(sorted(kids)): pos[k]=(pos[a][0]-0.35+0.7*j,0.0)
frames=[]
for step,(lab,edges,_) in enumerate(states):
    new=added[step]; mm=len(edges)
    fig,(ax1,ax2)=plt.subplots(2,1,figsize=(8,6.4),gridspec_kw={'height_ratios':[1.25,1]})
    fig.patch.set_facecolor('white')
    ax1.set_xlim(-0.8,m+0.8); ax1.set_ylim(-1.4,m/2+0.8); ax1.axis('off'); ax1.set_aspect('equal')
    ax1.plot([0,mm],[0,0],color='#999',lw=1)
    for a,b in edges:
        x,y=sorted((lab[a],lab[b])); isnew=new in (a,b)
        ax1.add_patch(Arc(((x+y)/2,0),y-x,y-x,theta1=0,theta2=180,color='#d1495b' if isnew else '#30638e',lw=2.6 if isnew else 1.3))
    for v,l in lab.items():
        c='#d1495b' if v==new else ('#edae49' if v==0 else '#30638e')
        ax1.plot(l,0,'o',color=c,ms=9); ax1.text(l,-0.9,str(l),ha='center',va='center',fontsize=9)
    ax1.set_title(f"step {step}: {mm+1} vertices, bracket lengths 1..{mm} each used once",fontsize=11)
    ax2.set_xlim(0,9.2); ax2.set_ylim(-0.5,2.4); ax2.axis('off')
    for a,b in edges:
        isnew=new in (a,b)
        ax2.plot([pos[a][0],pos[b][0]],[pos[a][1],pos[b][1]],color='#d1495b' if isnew else '#30638e',lw=2.6 if isnew else 1.3,zorder=1)
        ax2.text((pos[a][0]+pos[b][0])/2+0.07,(pos[a][1]+pos[b][1])/2,str(abs(lab[a]-lab[b])),fontsize=7,color='#666')
    for v,l in lab.items():
        c='#d1495b' if v==new else ('#edae49' if v==0 else '#30638e')
        ax2.plot(*pos[v],'o',color=c,ms=17,zorder=2); ax2.text(*pos[v],str(l),ha='center',va='center',fontsize=8,color='white',zorder=3,fontweight='bold')
    ax2.text(0.05,2.25,"same tree, same labels (small numbers = bracket lengths)",fontsize=9,color='#444')
    buf=io.BytesIO(); fig.savefig(buf,dpi=90); plt.close(fig); buf.seek(0); frames.append(Image.open(buf).convert('P',palette=Image.ADAPTIVE))
dur=[900]*len(frames); dur[-1]=3500
frames[0].save('build_F125.gif',save_all=True,append_images=frames[1:],duration=dur,loop=0)
frames[-1].save('last.png'); frames[6].save('mid.png')
print(len(frames),'frames; build order (final labels):',order[::-1])
