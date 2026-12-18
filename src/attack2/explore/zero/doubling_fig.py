# Picture of the doubling construction on the 7-vertex two-star with 0 on its middle.
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
def row(ax,y,n,edges,title,scale=1.0,col=None):
    ax.plot([0,6],[y,y],color='#999',lw=1)
    for x in range(n+1):
        X=x*scale; ax.plot(X,y,'o',color='#222',ms=5); ax.text(X,y-0.28,str(x),ha='center',va='top',fontsize=10)
    for i,(a,b) in enumerate(edges):
        A,B=a*scale,b*scale; t=np.linspace(0,np.pi,60); r=(B-A)/2
        ax.plot(A+r-r*np.cos(t),y+0.42*r*np.sin(t),color=(col[i] if col else '#3b82c4'),lw=2)
    ax.text(-0.3,y+1.5,title,fontsize=10,ha='left')
fig,ax=plt.subplots(figsize=(8,8.4))
g,r='#1f7a4d','#c0392b'
row(ax,6.6,3,[(0,3),(0,2),(1,2)],'1. A small tree, labelled gracefully: lengths 3, 2, 1',col=[g]*3)
row(ax,3.3,6,[(0,6),(0,4),(2,4)],'2. Double every label: lengths 6, 4, 2. The odd points 1, 3, 5 are empty',col=[g]*3)
ax.plot([1,3,5],[3.3]*3,'o',color='white',mec='#222',ms=6)
row(ax,0,6,[(0,6),(0,4),(2,4),(1,6),(3,6),(5,6)],'3. Hang a leaf from the top point onto each odd point: lengths 5, 3, 1',col=[g]*3+[r]*3)
ax.set_xlim(-0.5,6.5); ax.set_ylim(-0.7,8.6); ax.axis('off')
fig.savefig('notes/figs/doubling.png',dpi=150,bbox_inches='tight'); fig.savefig('notes/figs/doubling.svg',bbox_inches='tight')
