# figures/long_arms4_orient.png : LONG_ARMS_4.md. Left: a skeleton, each junction's chosen long stretch in blue,
# the branch it must outweigh shaded orange. Right: the two block orders. Run from the repository root.
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig,(a,b)=plt.subplots(1,2,figsize=(12,4.6),gridspec_kw={'width_ratios':[1,1.25]})
P={'u':(0,0),'v':(3,0),'p':(-1.4,0),'x':(0,-1.5),'y':(4.2,1.3),'z':(4.2,-1.3)}
for s,t,w in [('p','u',0),('u','x',0),('u','v',1),('v','y',1),('v','z',0)]:
    a.plot(*zip(P[s],P[t]),color='#1f6fd0' if w else '#666',lw=6 if w else 2,zorder=1)
for n in 'uv': a.plot(*P[n],'o',ms=15,color='black'); a.annotate(n,P[n],(0,14),textcoords='offset points',ha='center',fontsize=14)
a.text(-1.45,.15,'root',fontsize=12)
a.text(1.5,.2,"u's long stretch",color='#1f6fd0',ha='center',fontsize=11)
a.text(2.95,.95,"v's long\nstretch",color='#1f6fd0',ha='center',fontsize=11)
a.text(.15,-1.2,'C1: the branch u\nmust outweigh',color='#c60',fontsize=11)
a.text(3.7,-1.65,"v's lighter branch",color='#c60',fontsize=11)
a.plot(*zip(P['u'],P['x']),color='#f90',lw=9,alpha=.35); a.plot(*zip(P['v'],P['z']),color='#f90',lw=9,alpha=.35)
a.set_xlim(-1.7,5); a.set_ylim(-2,1.9); a.axis('off')
def row(y,title,blocks):
    x=0
    for name,w,c in blocks:
        b.add_patch(plt.Rectangle((x,y),w,.6,fc=c,ec='black')); b.text(x+w/2,y+.3,name,ha='center',va='center',fontsize=10); x+=w
    b.text(0,y+.75,title,fontsize=11)
row(2.0,'long stretch towards the root (page one)',[('other branch',2.2,'#ddd'),('u + 1 or 2\nletters of S',1.3,'#fff'),('lighter\nbranch B',1.6,'#fc8'),('rest of S',3,'#9cf')])
row(.2,'long stretch towards a child (this page)',[('parent\nstretch',1.4,'#ddd'),('u + 1 or 2\nletters of S',1.3,'#fff'),('lighter\nbranch C1',1.6,'#fc8'),('rest of S',2.4,'#9cf'),('beyond S\n(junction v ...)',1.7,'#ddd')])
b.text(0,-.35,'blocks of places, lowest at the left; S = the long stretch',fontsize=10)
b.set_xlim(-.1,8.6); b.set_ylim(-.5,3.1); b.axis('off')
plt.tight_layout(); plt.savefig('figures/long_arms4_orient.png',dpi=180)
