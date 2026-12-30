# python3 src/figs/micro_stick.py : the smallest pair that the note "lengths, numbers, waiting numbers, branch sizes and which hangs where" cannot tell apart (6 nodes).
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, matplotlib.patches as mp
fig,ax=plt.subplots(2,1,figsize=(7.5,6),dpi=200)
def arc(a,i,j,col,ls,above=True):
    a.add_patch(mp.Arc(((i+j)/2,0),abs(i-j),abs(i-j),theta1=0,theta2=180,color=col,lw=2,ls=ls))
for a,(title,new) in zip(ax,[('A path of 3 nodes still to hang on node 0: can be finished',[(0,5),(5,1),(1,4)]),
                            ('A fork of 3 nodes still to hang on node 0: cannot be finished',[(0,5),(5,1),(5,None)])]):
    for i,j in [(0,2),(2,3)]: arc(a,i,j,'black','-')
    if new[2][1] is not None:
        for i,j in new: arc(a,i,j,'#1f77b4','--')
    else:
        for i,j in new[:2]: arc(a,i,j,'#d62728','--')
        a.text(5,-.95,'here the other child of 5 needs length 3, and number 2 is taken.\nStarting with 4 instead: one child would need length 5 from 4.',ha='right',fontsize=8,color='#d62728')
    for x in range(6):
        a.add_patch(mp.Circle((x,0),.14,fc='black' if x in(0,2,3) else 'white',ec='black',zorder=3)); a.text(x,-.42,str(x),ha='center',fontsize=10)
    a.set_xlim(-.5,5.5); a.set_ylim(-1.35,2.75); a.set_aspect('equal'); a.axis('off'); a.set_title(title,fontsize=10)
fig.text(.5,.02,'Black: built (numbers 0, 2, 3; lengths 1, 2). Dashed: the part still to come. Both notes read the same.',ha='center',fontsize=9)
plt.tight_layout(rect=(0,.04,1,1)); plt.savefig('figures/micro_stick.png')
