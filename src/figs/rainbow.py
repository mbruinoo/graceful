# Graceful labelling as a "rainbow" tree: colour every possible arc by its length; a graceful tree uses each colour once.
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
n=6; cols={1:"#2b6cb0",2:"#3a8f5c",3:"#d99a1c",4:"#d1495b",5:"#7b4fa3"}
tree=[(0,5),(1,5),(1,4),(1,3),(2,3)]  # lengths 5,4,3,2,1
fig,axs=plt.subplots(1,2,figsize=(13,4.2))
for ax,edges,title in ((axs[0],[(i,j) for i in range(n) for j in range(i+1,n)],"Every possible arc between the numbers 0 to 5, coloured by its length"),
                       (axs[1],tree,"A graceful labelling of a 6-node tree: one arc of each colour")):
    for i,j in edges:
        d=j-i; ax.add_patch(Arc(((i+j)/2,0),d,d*0.9,theta1=0,theta2=180,color=cols[d],lw=2.2))
    for i in range(n):
        ax.scatter(i,0,s=420,color="#333",zorder=3); ax.text(i,0,str(i),color="white",ha="center",va="center",fontweight="bold",zorder=4)
    ax.set_xlim(-.5,n-.5); ax.set_ylim(-.4,2.6); ax.set_aspect("equal"); ax.axis("off"); ax.set_title(title,fontsize=11)
for d in cols: axs[0].plot([],[],color=cols[d],lw=3,label=f"length {d}")
axs[0].legend(loc="upper left",fontsize=8,frameon=False)
fig.savefig("figures/rainbow.png",dpi=150,bbox_inches="tight")
