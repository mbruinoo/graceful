import sys,random
sys.argv=[sys.argv[0],'7']
src=open('levels.py').read().replace("import pickle","").replace("pickle.dump(level,open('levels_%d.pkl'%M,'wb'))","")
exec(src)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
P7=[p for p in level if len(p)==7]
stuck=sorted(p for p in P7 if level[p]==99)
random.seed(1); easy=random.sample(sorted(p for p in P7 if level[p]==1),24)
def draw(ax,pos,col):
    m=len(pos)
    for i,p in enumerate(pos):
        L=i+1; ax.add_patch(Arc((p+L/2,0),L,L*0.9,theta1=0,theta2=180,color=col,lw=1.6))
    ax.plot(range(m+1),[0]*(m+1),'o',color='k',ms=3)
    for v in range(m+1): ax.text(v,-0.55,str(v),ha='center',fontsize=6)
    ax.set_xlim(-.5,m+.5); ax.set_ylim(-1,3.6); ax.axis('off'); ax.set_aspect('equal')
for name,S,col,title in [('stuck7',stuck,'#c0392b','The 24 labellings with 7 edges that cannot be built by adding leaves'),('easy7',easy,'#1f6fb2','24 labellings with 7 edges that can be built one leaf at a time')]:
    fig,axs=plt.subplots(6,4,figsize=(12,11))
    for ax,p in zip(axs.flat,S): draw(ax,p,col)
    fig.suptitle(title,fontsize=13); fig.tight_layout(); fig.savefig('../../../../notes/img/%s.png'%name,dpi=130); plt.close(fig)
