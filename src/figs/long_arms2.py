# the two block orders of src/lobster/LONG_ARMS_2.md (a shape drawing, not a labelling)
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Rectangle
fig,axs=plt.subplots(2,1,figsize=(10,5.4))
def draw(ax,title,blocks,edges):
    x=0; pos={}
    for name,w,c in blocks:
        ax.add_patch(Rectangle((x,-.45),w,.45,color=c)); ax.text(x+w/2,-.22,name,ha="center",va="center",fontsize=10); pos[name]=(x,w); x+=w+.25
    for a,fa,b,fb,lab,col in edges:
        p=pos[a][0]+pos[a][1]*fa; q=pos[b][0]+pos[b][1]*fb; h=min((q-p)*.32,1.5)
        ax.add_patch(Arc(((p+q)/2,0),q-p,2*h,theta1=0,theta2=180,color=col,lw=1.6)); ax.plot([p,q],[0,0],"o",color=col,ms=5)
        ax.text((p+q)/2,h+.07,lab,ha="center",fontsize=9,color=col)
    ax.set_xlim(-.2,x); ax.set_ylim(-.55,2.3); ax.axis("off"); ax.set_title(title,fontsize=11,loc="left")
draw(axs[0],"Order II: used when o(X) ≤ r(Y) + 3",
 [("tree G",3,"#cfe3f7"),("u + start of X",2.2,"#f7e3b0"),("rest of X",3.5,"#f4c7b8"),("arm Y",4,"#cdeac0")],
 [("tree G",.8,"u + start of X",.15,"u to G","#1f5fa8"),("u + start of X",.85,"rest of X",.2,"X goes on","#a8432a"),("u + start of X",.15,"arm Y",.5,"u to Y, over the rest of X","#2e7d32")])
draw(axs[1],"Order I: used when o(X) ≥ r(Y) + 4",
 [("tree G",3,"#cfe3f7"),("u + 1 letter of X",2.2,"#f7e3b0"),("arm Y",3,"#cdeac0"),("rest of X",5,"#f4c7b8")],
 [("tree G",.8,"u + 1 letter of X",.15,"u to G","#1f5fa8"),("u + 1 letter of X",.3,"arm Y",.2,"u to Y","#2e7d32"),("u + 1 letter of X",.85,"rest of X",.6,"X goes on, over Y","#a8432a")])
plt.tight_layout(); plt.savefig("figures/long_arms2_orders.png",dpi=200)
