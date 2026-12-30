"""The running tab on the author's example: figures/star_tab.png. Re-checks the labelling and that each slice is a legal end star."""
import os, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, networkx as nx
O,G,P,B='#f0a030','#4fb06a','#9b6fc9','#5b9bd5'
E=[(2,4),(4,3),(2,5),(5,1),(2,7),(7,0),(0,6)]; T=nx.Graph(E); assert sorted(abs(a-b) for a,b in E)==list(range(1,8)) and sorted(T)==list(range(8))
cuts=[(0,[6],7,O),(5,[1],2,G),(4,[3],2,P)]; R=T.copy(); num={}; ln={}
for c,L,a,col in cuts:
    e=nx.eccentricity(R); assert any(e[x]==max(e.values()) for x in L) and set(R[c])==set(L)|{a}
    for x in L+[c]: num[x]=col
    for x in L+[a]: ln[abs(x-c)]=col
    R.remove_nodes_from(L+[c])
for v in R: num[v]=B
for a,b in R.edges: ln[abs(a-b)]=B
pos={3:(0,1),4:(1,1),2:(2,1),7:(3,1),0:(4,1),6:(5,1),5:(2,0),1:(3,0)}
f,(a1,a2)=plt.subplots(2,1,figsize=(7,6.2),height_ratios=[1,1.25])
for a,b in E: a1.plot(*zip(pos[a],pos[b]),color=ln[abs(a-b)],lw=5,zorder=1)
for v,p in pos.items(): a1.scatter(*p,s=620,color=num[v],edgecolor='k',zorder=2); a1.text(*p,v,ha='center',va='center',fontsize=14,fontweight='bold')
a1.axis('off'); a1.margins(.1,.35)
rows=[('whole tree',set()),('cut 0-6',{O}),('cut 5-1',{O,G}),('cut 4-3',{O,G,P})]
for i,(t,paid) in enumerate(rows):
    y=-i; a2.text(-.9,y,t,ha='right',va='center',fontsize=12)
    for x0,vals,col in((0,range(8),num),(9.2,range(1,8),ln)):
        for j,v in enumerate(vals):
            on=col[v] in paid; a2.add_patch(plt.Rectangle((x0+j-.45,y-.38),.9,.76,facecolor=col[v] if on else 'white',edgecolor='#999')); a2.text(x0+j,y,v,ha='center',va='center',fontsize=12,color='k' if on else '#bbb')
a2.text(3.5,.75,'numbers handed back',ha='center',fontsize=12,fontweight='bold'); a2.text(12.2,.75,'lengths handed back',ha='center',fontsize=12,fontweight='bold')
a2.set_xlim(-4,16); a2.set_ylim(-3.6,1.2); a2.axis('off')
f.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../figures/star_tab.png'),dpi=90,bbox_inches='tight')
