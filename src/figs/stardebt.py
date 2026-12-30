"""Star debts: the author's example, the smallest break, and how many debts are needed. Writes figures/stardebt.png. Every labelling drawn is re-checked."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np
B,O,G,RD='#5b9bd5','#f0a93b','#6cbf6c','#c0392b'
def check(n,E):
    assert sorted({v for e in E for v in e})==list(range(n)) and sorted(abs(a-b) for a,b in E)==list(range(1,n))
def draw(axt,axl,n,E,pos,col,joins,ring,title):
    check(n,E); ec=lambda a,b:'k' if (a,b) in joins else col[a]
    for a,b in E:
        axt.plot(*zip(pos[a],pos[b]),color=ec(a,b),lw=3,ls='--' if (a,b) in joins else '-',zorder=1)
        t=np.linspace(0,np.pi,80); l=abs(a-b); axl.plot((a+b)/2+l/2*np.cos(t),.35*l*np.sin(t),color=ec(a,b),lw=2.6,ls='--' if (a,b) in joins else '-',zorder=1)
        axl.text((a+b)/2,.35*l+.04,str(l),ha='center',va='bottom',fontsize=10,color=ec(a,b))
    for v in range(n):
        for ax,p in((axt,pos[v]),(axl,(v,0))):
            ax.scatter(*p,s=430,color=col[v],edgecolor='k',zorder=3); ax.text(*p,str(v),ha='center',va='center',fontweight='bold',zorder=4)
            if v==ring: ax.scatter(*p,s=800,facecolor='none',edgecolor=RD,lw=2.5,zorder=2)
    axt.set_title(title,loc='left',fontsize=12.5,fontweight='bold'); axt.axis('off'); axl.axis('off')
    xs=[p[0] for p in pos.values()]; ys=[p[1] for p in pos.values()]
    axt.set_xlim(min(xs)-.6,max(xs)+.6); axt.set_ylim(min(ys)-.6,max(ys)+.6); axl.set_xlim(-.6,n-.4); axl.set_ylim(-.45,.35*n)
f=plt.figure(figsize=(12,13)); g=f.add_gridspec(3,2,height_ratios=[1,1,1.05],hspace=.62,wspace=.12)
E1=[(2,4),(4,3),(2,5),(5,1),(2,7),(7,0),(0,6)]
draw(f.add_subplot(g[0,0]),a:=f.add_subplot(g[0,1]),8,E1,{3:(0,1),4:(1,1),2:(2,1),7:(3,1),0:(4,1),6:(5,1),5:(2,0),1:(3,0)},{v:O if v in(0,6) else B for v in range(8)},{(7,0)},7,'1. Your example: slice off the star 0-6')
a.text(3.5,-.95,'The blue rest owes numbers 0 and 6 and lengths 6 and 7. The orange star\npays them, hung at node 7 (red ring).',ha='center',va='top',fontsize=10.5)
E2=[(5,0),(0,6),(5,1),(1,4),(5,3),(3,2)]; col={0:O,6:O,1:G,4:G,5:B,3:B,2:B}
draw(f.add_subplot(g[1,0]),a:=f.add_subplot(g[1,1]),7,E2,{6:(0,1),0:(1,1),5:(2,1),1:(3,1),4:(4,1),3:(2,0),2:(3,0)},col,{(5,0),(5,1)},5,'2. The smallest break: the second slice')
a.text(3,-.85,'Slice orange: the rest uses 1 to 5, no holes, graceful on its own.\nSlice green next: the rest is 2, 3, 5, with a hole at 4. Every labelling of this\ntree leaves a hole by the second slice.',ha='center',va='top',fontsize=10.5)
ax=f.add_subplot(g[2,:]); x=np.arange(4); one=[2,2,2,2]; two=[16,22,28,34]
b1=ax.bar(x-.18,one,.34,color=B,label='remember only where the star hangs'); b2=ax.bar(x+.18,two,.34,color=RD,label='remember one more node (it must sit on 0)')
for b in list(b1)+list(b2): ax.text(b.get_x()+b.get_width()/2,b.get_height()+.5,str(int(b.get_height())),ha='center',fontsize=12)
ax.set_xticks(x,[f'{n} nodes' for n in(8,9,10,11)],fontsize=11); ax.set_ylim(0,40); ax.set_yticks([]); ax.legend(frameon=False,fontsize=11,loc='upper left')
ax.set_title('3. How many different debts must be allowed so that every rest can owe one of them (stars with one leaf)',loc='left',fontsize=12.5,fontweight='bold')
for s in('top','right','left'): ax.spines[s].set_visible(False)
f.savefig(__file__.rsplit('/src/',1)[0]+'/figures/stardebt.png' if '/src/' in __file__ else '../../figures/stardebt.png',dpi=130,bbox_inches='tight')
