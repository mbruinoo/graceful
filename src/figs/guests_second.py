import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch
fig,ax=plt.subplots(figsize=(9,3.6),dpi=200)
for x,w,n,c in [(0,4,'R1 (holds the first spine node)\nplaces 0, 1, 2, ...','#cfe3f7'),(4,2,'a (holds the last\nspine node)','#fde2b3'),(6,4,'R2 (the middle of the stretch)','#d9efd3')]:
    ax.add_patch(Rectangle((x,0),w,.5,fc=c,ec='k')); ax.text(x+w/2,.25,n,ha='center',va='center',fontsize=8)
def arc(x1,x2,h,col,lab):
    ax.add_patch(FancyArrowPatch((x1,.5),(x2,.5),connectionstyle=f'arc3,rad={-h}',arrowstyle='-',color=col,lw=2))
    ax.text((x1+x2)/2,.5+h*abs(x2-x1)/2+.08,lab,ha='center',fontsize=8,color=col)
arc(1.6,6.4,.55,'#c0392b','edge R1 to R2: must take the sum missing at boundary 1,\nso the R1 end sits "nodes of a" further from the top than\nthe R2 end sits from the bottom')
arc(5.3,6.9,.6,'#1e6fb8','edge a to R2:\nboundary 2')
for x,n in [(4,'boundary 1'),(6,'boundary 2')]:
    ax.plot([x,x],[-.25,.5],'k--',lw=1); ax.text(x,-.4,n,ha='center',fontsize=8)
ax.text(5,-.75,'Both ends of R2 are then counted from its bottom. A piece with guests only comes with one end at each rim.',ha='center',fontsize=8)
ax.set_xlim(-.2,10.2); ax.set_ylim(-.9,2.5); ax.axis('off'); fig.tight_layout(); fig.savefig('figures/guests_second.png')
