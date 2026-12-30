"""python3 src/figs/longest_shapes.py -> figures/longest_shapes.png and figures/next_longest.png (src/zeronode/WRITEUP.md, 'Second pass')"""
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.patches import Arc
def line(ax,pos,E,hi,title):
    n=len(pos); assert sorted(pos.values())==list(range(n)) and sorted(abs(pos[a]-pos[b]) for a,b in E)==list(range(1,n))
    for a,b in E:
        l,r=sorted((pos[a],pos[b])); h=(a,b)==hi
        ax.add_patch(Arc(((l+r)/2,0),r-l,(r-l)*.6,theta1=0,theta2=180,color="#d9480f" if h else "#8a8a8a",lw=2.2 if h else 1))
    ax.plot([0,n-1],[0,0],color="#333",lw=.6)
    for v,x in pos.items():
        ax.plot(x,0,"o",ms=5,color="#d9480f" if v in hi else "#333"); ax.text(x,-.5,f"{x}\n{v.strip(' .')}",ha="center",va="top",fontsize=7)
    ax.set_title(title,fontsize=10); ax.set_xlim(-1,n); ax.set_ylim(-2.6,(n-1)*.31); ax.set_aspect("equal"); ax.axis("off")
fig,ax=plt.subplots(2,1,figsize=(10,7),dpi=200)
# two stars, centres u and v two apart, a = b = 2 (N = 6, y = 3): C = {3} + {1,2}
line(ax[0],{'u':0,'m':6,'v':3,'leaf of u':4,'leaf of u ':5,'leaf of v':1,'leaf of v ':2},[('u','m'),('m','v'),('u','leaf of u'),('u','leaf of u '),('v','leaf of v'),('v','leaf of v ')],('u','m'),
     "Two stars, centres 2 apart, 2 leaves each: N = 6 has the divisor y = 3, so the edge u-m can be longest")
# star with 10 leaves against a node with two legs of 2 (N = 15 = 5 x 3)
pos={'u':0,'m':15,'p':3,'q':12,'r':9,'s':6}; E=[('u','m'),('m','p'),('p','q'),('m','r'),('r','s')]
for i,x in enumerate(sorted(set(range(16))-set(pos.values()))): pos[' '*i+'.']=x; E.append(('u',' '*i+'.'))
line(ax[1],pos,E,('u','m'),"10 leaves at u, two legs of 2 at m: N = 15 is a multiple of 5, so the edge u-m can be longest (16 nodes)")
plt.tight_layout(); plt.savefig("figures/longest_shapes.png")
# next longest: the smallest pair of the 'other' kind
fig,ax=plt.subplots(figsize=(8,3),dpi=200)
P={'u':(2,0),'v':(3,0),'w':(1,0),'x':(0,0),'c':(4,0),'1':(5,.8),'2':(5,0),'3':(5,-.8)}
for a,b in [('u','v'),('u','w'),('w','x'),('v','c'),('c','1'),('c','2'),('c','3')]:
    ax.plot(*zip(P[a],P[b]),color="#d9480f" if (a,b)==('u','v') else "#1f5fbf" if (a,b)==('u','w') else "#777",lw=2.5 if a=='u' else 1.2)
for k,(x,y) in P.items(): ax.plot(x,y,"o",ms=9,color="#333"); ax.text(x,y+.18,"" if k.isdigit() else k,ha="center",fontsize=10)
ax.text(2.5,-.35,"longest (7)",ha="center",color="#d9480f"); ax.text(1.5,-.35,"next (6): never",ha="center",color="#1f5fbf")
ax.set_title("uv can be the longest edge, but then uw is never the next longest (u on 0, v on 7)",fontsize=10); ax.set_xlim(-.4,5.6); ax.set_ylim(-1.1,1.1); ax.axis("off")
plt.tight_layout(); plt.savefig("figures/next_longest.png")
