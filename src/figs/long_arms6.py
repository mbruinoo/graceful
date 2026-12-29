# figures/long_arms6_rule.png : LONG_ARMS_6.md. Top: the rule of section 2 (a junction u and its short parent stretch R
# inserted into one child's line, the other child's line put above).  Bottom: the four choices of section 3 cover every
# position (drawn for branch lengths 2 and 1).  Run from the repository root.
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Rectangle
fig,(ax,bx)=plt.subplots(2,1,figsize=(11,7),gridspec_kw={'height_ratios':[3,2]})
def box(x0,x1,col,lab,y=0):
    ax.add_patch(Rectangle((x0,y-.12),x1-x0,.24,fc=col,ec='white',alpha=.85)); ax.text((x0+x1)/2,y-.32,lab,ha='center',fontsize=10,color=col)
def edge(p,q,col,free=None):
    ax.add_patch(Arc(((p+q)/2,.12),abs(q-p),min(1.6,.25+abs(q-p)*.28),theta1=0,theta2=180,color=col,lw=1.6))
    for e in (p,q):
        ax.plot(e,.12,'o',ms=7,mfc='white' if e==free else col,mec=col,zorder=4)
    ax.plot([(p+q)/2]*2,[.0,.2],color=col,lw=.8,ls=':')
# P: block A (holds P's root on its top) and the rest of P ; then u, R inserted above A ; F on top
box(0,3,'#1f6fd0','A: top block of child P'); box(3,4,'#c0392b','R: parent stretch')
box(4,5.6,'#7fb0ea','rest of P'); box(5.6,10,'#e8801a','child F (its whole line)')
ax.plot(3,0,'s',ms=12,color='black',zorder=5); ax.text(3,-.55,'u (junction)',ha='center',fontsize=10)
edge(3,3,'black'); edge(3,3,'black')
edge(3,2*5.6-3,'#c0392b',free=2*5.6-3)            # u - F
ax.text(7.6,1.25,"u to F's root: F's end is free (hollow),\n mirror image of u in the line P | F",fontsize=9,color='#c0392b')
p,m=1.2,4                                          # an old edge of P across the new gap: free end absorbs R
edge(2*m-5.3,5.3,'#1f6fd0',free=2*m-5.3)
ax.text(.1,1.2,'an old edge of P across the gap:\nit has a free end, which moves by at most |R|',fontsize=9,color='#1f6fd0')
ax.plot([4,4],[-.2,1.5],color='gray',lw=1,ls='--'); ax.text(4.05,1.42,"gap above R: the new root's gap",fontsize=9,color='gray')
ax.set_xlim(-.2,10.2); ax.set_ylim(-.7,1.65); ax.axis('off'); ax.set_title('one rule joins two children at a junction',fontsize=12)
B,S=2,1
for k,(a,b,lab,col) in enumerate([(0,S,'P = small child, other above','#3a9d4a'),(S,2*S,'P = big child, other below','#8e44ad'),
        (B-S,B,'P = big child, other above','#1f6fd0'),(B,B+S,'P = small child, other below','#e8801a')]):
    y=3-k; bx.add_patch(Rectangle((a,y-.3),b-a,.6,fc=col,alpha=.8)); bx.text(3.1,y,lab,va='center',fontsize=10,color=col)
bx.set_xlim(0,4.6); bx.set_ylim(-.6,3.6); bx.set_yticks([]); bx.set_xticks([0,1,2,3]); bx.set_xticklabels(['0','S = 1','B = 2','B + S = 3'])
bx.set_title('where the new root can be put: the four choices cover everything while B < 3S',fontsize=12)
for s in ('top','right','left'): bx.spines[s].set_visible(False)
plt.tight_layout(); plt.savefig('figures/long_arms6_rule.png',dpi=150)
