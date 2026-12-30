"""Five copies of one piece, numbered so that every node position and every edge uses each remainder mod 5 once.
Top nodes of copy i get i (plus a constant per position), bottom nodes 2i. Asserted before drawing."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
K=5
# piece: tops a, c, d ; bottoms b, e ; edges a-b, c-b, c-e, d-b
pos={'a':(0,1),'b':(1,0),'c':(2,1),'d':(1,1),'e':(3,0)}
top={'a':0,'d':1,'c':2}; bot={'b':0,'e':1}
E=[('a','b'),('d','b'),('c','b'),('c','e')]; col=['#1f77b4','#ff7f0e','#2ca02c','#9467bd']
num=lambda v,i:(i+top[v])%K if v in top else (2*i+bot[v])%K
for v in pos: assert sorted(num(v,i) for i in range(K))==list(range(K))
for t,b in E: assert sorted((num(t,i)-num(b,i))%K for i in range(K))==list(range(K))
fig,ax=plt.subplots(figsize=(15,4.3))
for i in range(K):
    ox=i*4.3
    for (t,b),c in zip(E,col):
        (x,y),(X,Y)=pos[t],pos[b]
        ax.plot([ox+x,ox+X],[y*1.6,Y*1.6],color=c,lw=3,zorder=1)
        f=.42; ax.text(ox+x+(X-x)*f,1.6*(y+(Y-y)*f),str((num(t,i)-num(b,i))%K),color='white',fontsize=11,ha='center',va='center',
            bbox=dict(boxstyle='round,pad=.25',fc=c,ec='none'),zorder=3)
    for v,(x,y) in pos.items():
        ax.scatter([ox+x],[y*1.6],s=520,color='#dddddd',edgecolor='#333333',zorder=2)
        ax.text(ox+x,y*1.6,str(num(v,i)),ha='center',va='center',fontsize=14,zorder=4)
    ax.text(ox+1.5,2.25,f'copy {i+1}',ha='center',fontsize=13)
ax.text(10.1,3.0,'One small piece of tree, five copies, counting mod 5',ha='center',fontsize=16)
ax.text(10.1,-.75,'Compare the same spot in all five copies: every node and every edge (upper number minus lower number) shows 0, 1, 2, 3, 4 once each.',ha='center',fontsize=13)
ax.set_xlim(-.6,20.8); ax.set_ylim(-1.1,3.4); ax.axis('off')
fig.savefig('figures/balanced_copies.png',dpi=110,bbox_inches='tight')
