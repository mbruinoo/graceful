"""python3 src/figs/stiff_side.py -> figures/stiff_side.png: a stiff side and an allowed one (notes/proofs/lobster_every_node_27dec.md, section 2)."""
import os, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
R=os.path.join(os.path.dirname(__file__),"..","..")
def draw(ax,word,title,col):
    ax.set_title(title,fontsize=13,color=col,loc="left")
    def node(x,y,c="#222",s=60): ax.scatter([x],[y],s=s,color=c,zorder=3)
    def edge(a,b,c="#555"): ax.plot([a[0],b[0]],[a[1],b[1]],color=c,lw=1.6,zorder=2)
    node(-1.2,0,"#d95f02",140); ax.text(-1.2,.3,"v",ha="center",fontsize=13)
    prev=(-1.2,0)
    for i,l in enumerate(word):
        x=i*1.2; c="#aaa" if i<3 else ("#222" if i<len(word)-1 else col)
        node(x,0,c); edge(prev,(x,0),c); prev=(x,0)
        if l>=1: node(x,-.6,c); edge((x,0),(x,-.6),c)
        if l==2: node(x,-1.2,c); edge((x,-.6),(x,-1.2),c)
        if l==3:
            for dx in (-.3,.3): node(x+dx,-1.2,c); edge((x,-.6),(x+dx,-1.2),c)
        ax.text(x,.3,str(l),ha="center",fontsize=12,color=c)
    ax.text(1.2,-1.75,"first 3 letters: left out",ha="center",color="#888",fontsize=11)
    ax.text((len(word)-1)*1.2,-1.75,"last letter",ha="center",color=col,fontsize=11)
    ax.set_xlim(-1.8,len(word)*1.2); ax.set_ylim(-2,.7); ax.set_aspect("equal"); ax.axis("off")
W=[2,0,2, 1,3,1,1,3,1]
fig,axs=plt.subplots(2,1,figsize=(9,5))
draw(axs[0],W+[0],"Stiff: after the left-out letters only 1s and 3s, and the last is 0","#c0392b")
draw(axs[1],W+[1],"Allowed: the same, but the last letter is 1","#1a7f37")
fig.tight_layout(); fig.savefig(os.path.join(R,"figures","stiff_side.png"),dpi=150)
