import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
col={'p0':'#cfe3f7','p1':'#fde2b3','p2':'#d9efd3','G':'#f4c6c2'}
rows=[('I: root low',[('p0',3),('p1',5),('G',5)]),('II: root in the lower middle',[('p0',4),('p1',1),('p2',3),('G',5)]),
      ('III: root in the upper middle',[('G',5),('p2',4),('p0',1),('p1',3)]),('IV: root near the top',[('p2',3),('G',5),('p0',4),('p1',1)])]
fig,ax=plt.subplots(figsize=(9,3.4),dpi=200)
for i,(name,bl) in enumerate(rows):
    y=3-i; x=0
    for b,w in bl:
        ax.add_patch(Rectangle((x,y),w,.55,fc=col[b],ec='k'));ax.text(x+w/2,y+.27,'G (the tip)' if b=='G' else b,ha='center',va='center',fontsize=8)
        if b=='p0': ax.plot([x+w,x+w],[y-.05,y+.75],color='#c0392b',lw=2);ax.text(x+w,y+.72,'root',color='#c0392b',ha='center',fontsize=7)
        x+=w
    ax.text(13.3,y+.27,name,va='center',fontsize=8)
ax.text(0,-.45,'bottom of the line on the left. The stretch is cut p0, p1, p2 from the root end; G hangs on its far end.',fontsize=8)
ax.set_xlim(-.2,18.5);ax.set_ylim(-.6,4);ax.axis('off');fig.tight_layout();fig.savefig('figures/guests_tip.png')
