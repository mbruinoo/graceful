# Picture: a growth placement read as a tree numbered by arrival order (a "recursive tree").
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
edges=[(0,4),(0,3),(1,3),(2,3)]            # longest arc first; each arc brings one fresh node
arr={0:1,4:2,3:3,1:4,2:5}                  # arrival order
fig,ax=plt.subplots(1,2,figsize=(12,4.2),gridspec_kw={"width_ratios":[6,4]})
a=ax[0]
for (u,v) in edges:
    d=abs(u-v); a.add_patch(Arc(((u+v)/2,0),d,d*0.9,theta1=0,theta2=180,color="#1f5fa8",lw=2.2)); a.text((u+v)/2,d*0.45+0.12,str(d),ha="center",color="#1f5fa8",fontsize=9)
for i in range(5):
    a.plot(i,0,"o",ms=18,color="#1f5fa8",zorder=3); a.text(i,0,str(i),ha="center",va="center",color="white",zorder=4)
    a.text(i,-0.55,"arrives %s"%["1st","2nd","3rd","4th","5th"][arr[i]-1],ha="center",fontsize=8,color="#c0392b")
a.set_xlim(-0.7,4.7); a.set_ylim(-1,2.4); a.set_aspect("equal"); a.axis("off")
a.set_title("Linear diagram, arcs placed longest first:\neach arc brings in one new node",fontsize=10)
b=ax[1]; pos={1:(1,3),2:(0,2),3:(2,2),4:(1.3,1),5:(2.7,1)}
for (u,v) in edges:
    x1,y1=pos[arr[u]]; x2,y2=pos[arr[v]]; b.plot([x1,x2],[y1,y2],color="#c0392b",lw=2)
for k,(x,y) in pos.items():
    b.plot(x,y,"o",ms=20,color="#c0392b",zorder=3); b.text(x,y,str(k),ha="center",va="center",color="white",zorder=4)
b.set_xlim(-0.6,3.3); b.set_ylim(0.4,3.6); b.axis("off")
b.set_title("The same tree, nodes numbered by arrival:\nevery node hangs from an earlier one",fontsize=10)
plt.tight_layout(); plt.savefig("figures/arrival_tree.png",dpi=150)
