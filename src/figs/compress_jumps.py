"""figures/compress_jumps.png: the smallest tree that needs jumps (spider with three legs of 2 nodes), and how far
the best choice stays above the least possible.  python3 src/figs/compress_jumps.py"""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
fig,(a,b)=plt.subplots(1,2,figsize=(12,3.8),dpi=200,gridspec_kw={'width_ratios':[1.35,1]})
E=[(0,6),(0,5),(1,5),(1,4),(3,5),(2,3)]          # steps of the left end: 0 1 0 2 -1
col=['#1f6fb2']*4+['#d97706','#15803d']
for (u,v),c in zip(E,col):
    d=v-u; a.add_patch(Arc(((u+v)/2,0),d,d*.75,theta1=0,theta2=180,color=c,lw=2.4))
    a.text((u+v)/2,d*.375+.06,str(d),ha='center',va='bottom',color=c,fontsize=10)
a.plot(range(7),[0]*7,'ko',ms=7)
for i in range(7): a.text(i,-.22,str(i),ha='center',va='top')
a.set_xlim(-.5,6.5); a.set_ylim(-.9,2.8); a.axis('off')
a.set_title('Three legs of 2 nodes. Left ends 0 0 1 1 3 2: steps 0, +1, 0, +2, -1\nblue: a caterpillar; orange, then green: the two breaks',fontsize=10)
n=[7,8,9,10,11,12,13,14]
b.plot(n,[2.11,1.98,1.96,1.87,1.75,1.95,1.87,1.98],'o-',label='chosen labellings')
b.plot(n,[1.93,3.24,3.36,3.68,4.55,4.73,5.30,5.76],'s--',color='#999999',label='control: steps shuffled')
b.set_xlabel('nodes'); b.set_ylabel('bits per tree above the least possible'); b.set_ylim(0,6.2); b.legend(frameon=False)
fig.tight_layout(); fig.savefig('figures/compress_jumps.png')
