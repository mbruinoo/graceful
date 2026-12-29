# figures/long_arms4_ends.png: where an end junction may sit, and the two block orders used there (shape drawing).
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
fig,(a,b)=plt.subplots(2,1,figsize=(9,5.6),gridspec_kw={'height_ratios':[1,1.15]})
def seg(ax,p,q,col,lab,off):
    ax.plot([p[0],q[0]],[p[1],q[1]],color=col,lw=6,solid_capstyle='round')
    ax.text((p[0]+q[0])/2+off[0],(p[1]+q[1])/2+off[1],lab,ha='center',va='center',fontsize=11)
u=(3,0);w=(6,0)
seg(a,(1,1),u,'#1f6fd0','X: long arm (160+ nodes)',(-2.0,.15))
seg(a,(1,-1),u,'#999999','Y: any arm (75+)',(-1.9,-.1))
seg(a,u,w,'#999999','R (no junction needs to choose it)',(0,.3))
seg(a,w,(8,1),'#999999','free end: root',(1.8,.15))
seg(a,w,(8,-1),'#1f6fd0','chosen by w',(1.6,-.15))
for p,n in((u,'u'),(w,'w')):
    a.plot(*p,'ko',ms=9);a.text(p[0],p[1]-.35,n,ha='center',fontsize=12)
a.set_xlim(-2.4,11);a.set_ylim(-1.5,1.6);a.axis('off')
a.set_title('u has no heavy stretch: both arms may be equal',fontsize=12)
def row(y,name,blocks):
    x=0
    b.text(-.2,y+.3,name,ha='right',va='center',fontsize=10)
    for lab,wd,col in blocks:
        b.add_patch(Rectangle((x,y),wd,.6,fc=col,ec='k'));b.text(x+wd/2,y+.3,lab,ha='center',va='center',fontsize=10);x+=wd+.08
row(1,'order II\nX is not too\nheavy on u\'s colour',[('R',2.2,'#dddddd'),('u + 20 letters of X',2.3,'#bcd6f5'),('rest of X',2.6,'#bcd6f5'),('Y',2.2,'#eeeeee')])
row(0,'order I\notherwise',[('R',2.2,'#dddddd'),('u + 1 letter',1.3,'#bcd6f5'),('Y',2.2,'#eeeeee'),('rest of X',3.6,'#bcd6f5')])
b.text(4.8,-.35,'blocks of numbers, lowest at the left',ha='center',fontsize=9)
b.set_xlim(-2.2,10);b.set_ylim(-.55,1.75);b.axis('off')
plt.tight_layout();plt.savefig('figures/long_arms4_ends.png',dpi=160)
