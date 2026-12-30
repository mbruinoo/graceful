"""A star that pays back a complete set of remainders mod 3 (method of Grannell, Griggs, Holroyd 2001). Own drawing."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from collections import Counter
P={'a':(0,0),'b':(1.5,0),'c':(3,0),'d':(4.5,0),'x':(6.2,1.1),'y':(6.2,0),'z':(6.2,-1.1)}
R={'a':0,'b':0,'c':1,'d':2,'x':0,'y':1,'z':2}          # remainders after dividing by 3
up={'b','d'}                                              # a tree edge counts upper number minus lower number
E=[('a','b'),('c','b'),('c','d'),('x','d'),('y','d'),('z','d')]
L={e:(R[e[1]]-R[e[0]])%3 for e in E}
assert all(e[1] in up and e[0] not in up for e in E)
for V,F in ((list('abcd'),E[:3]),(list(P),E)):
    q=len(F)
    assert Counter(R[v] for v in V)==Counter(i%3 for i in range(q+1)) and Counter(L[e] for e in F)==Counter(i%3 for i in range(1,q+1))
assert sorted(R[v] for v in 'xyz')==[0,1,2]==sorted(L[e] for e in E[3:])
fig,ax=plt.subplots(figsize=(7.4,3.5),dpi=110); old,new='#5B9BD5','#F0A93B'
for i,(s,t) in enumerate(E):
    c=new if i>2 else old; (a,b),(p,q)=P[s],P[t]; ax.plot([a,p],[b,q],color=c,lw=4,zorder=1)
    ax.text((a+p)/2,(b+q)/2,str(L[s,t]),fontsize=12,ha='center',va='center',zorder=2,bbox=dict(boxstyle='round,pad=.18',fc='white',ec=c,lw=1.3))
for v,(x,y) in P.items():
    ax.scatter(x,y,s=520,color=new if v in 'xyz' else old,edgecolor='black',zorder=3); ax.text(x,y,str(R[v]),ha='center',va='center',fontsize=13,weight='bold',zorder=4)
ax.text(2.2,1.45,'the rest (blue)',ha='center',fontsize=12); ax.text(6.2,1.75,'the cut leaves (orange)',ha='center',fontsize=12)
ax.text(3.1,-2.0,'Every number is a remainder after dividing by 3.\nOrange numbers: 0, 1, 2.  Orange lengths: 0, 1, 2.  One full set of each, so nothing is owed.',ha='center',va='center',fontsize=11)
ax.set_xlim(-.6,7.4); ax.set_ylim(-2.5,2.1); ax.axis('off'); fig.savefig('figures/neutral_star.png',bbox_inches='tight')
