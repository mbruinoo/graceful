import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from collections import Counter
E=[(0,2),(0,3),(1,2)]; m=3
def up(g1,g2,z): return z+(z>=g1)+(z>=g2)
def after(g1,g2,u,v):
    old=[(up(g1,g2,a),up(g1,g2,b)) for a,b in E]
    new=[tuple(sorted((g1,up(g1,g2,u)))),tuple(sorted((g2+1,up(g1,g2,v))))]
    return old,new,[g1,g2+1]
INK='#222'; NEW='#1a7f5a'; BAD='#c0392b'
def draw(ax,old,new,pts,n,title,verdict,good):
    L=Counter(b-a for a,b in old+new)
    for (a,b),isnew in [(e,False) for e in old]+[(e,True) for e in new]:
        d=b-a; bad=L[d]>1
        col=BAD if bad else (NEW if isnew else INK)
        ax.add_patch(Arc(((a+b)/2,0),d,d*0.9,theta1=0,theta2=180,color=col,lw=2.6 if isnew or bad else 1.6))
        ax.text((a+b)/2,d*0.45+0.12,str(d),ha='center',va='bottom',fontsize=12,color=col,fontweight='bold' if isnew or bad else 'normal')
    ax.plot([-0.4,n+0.4],[0,0],color='#999',lw=1)
    for z in range(n+1):
        c=NEW if z in pts else INK
        ax.plot(z,0,'o',ms=11,color=c,zorder=5); ax.text(z,-0.38,str(z),ha='center',va='top',fontsize=12,color=c)
    ax.set_xlim(-0.6,5.6); ax.set_ylim(-1.5,3.0); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title(title,fontsize=12.5,loc='left')
    ax.text(-0.5,-1.25,verdict,fontsize=12,color=NEW if good else BAD,fontweight='bold')
fig,ax=plt.subplots(2,2,figsize=(11,7.6))
draw(ax[0,0],E,[],[],3,'Start: a graceful placement (widths 1, 2, 3)','',True)
o,nw,p=after(1,1,1,3); draw(ax[0,1],o,nw,p,5,'Two new points in the gap between 0 and 1,\nhung on old points 1 and 3','Valid: widths 1 2 3 4 5, each once',True)
o,nw,p=after(1,1,0,3); draw(ax[1,0],o,nw,p,5,'Same gap, hung on old points 0 and 3','Invalid: width 1 twice, width 2 missing',False)
o,nw,p=after(0,4,3,0); draw(ax[1,1],o,nw,p,5,'One new point at each end','Invalid whatever you hang them on:\nold widths stay 1 2 3, and width 5 needs both new points',False)
fig.suptitle('Adding two leaves at once: the new points are green; a repeated width is red',fontsize=13.5)
fig.tight_layout(); fig.savefig('two_leaf_valid_invalid.png',dpi=150)
