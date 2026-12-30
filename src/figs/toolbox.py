"""figures/toolbox.png from src/toolbox/runs/*.txt; the leftover tree is labelled by search and re-checked here."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, sys
from matplotlib.patches import Arc
D={}
for b in range(5,10):
    for l in open(f'src/toolbox/runs/bricks{b}.txt'):
        p=l.split(' | ')
        if p[0].isdigit() and len(p)>7: D[b,int(p[0])]=tuple(100*int(x)/int(p[1]) for x in p[2:7])
src=open('src/toolbox/all_at_once.py').read().split('T={n:')[0]; sys.argv=['x']; exec(src)
E1='((((()()())))((()())(())))'; a=dec(E1); n=len(a); f=list(next(labellings(a))); ed=[(v,w) for v in range(n) for w in a[v] if v<w]
assert sorted(f)==list(range(n)) and sorted(abs(f[v]-f[w]) for v,w in ed)==list(range(1,n)); assert any(E1==rc(a,0) for _ in [0])
fig=plt.figure(figsize=(12.5,9.6)); A=fig.add_axes([.07,.56,.4,.34]); xs=range(9,17)
for i,(nm,c) in enumerate((('joining only','#5B9BD5'),('families only','#70AD47'),('copies only','#A5A5A5'))):
    k={0:0,1:2,2:1}[i]; A.plot(xs,[D[7,x][k] for x in xs],c=c,lw=2.5); A.text(16.1,D[7,16][k],nm,color=c,va='center',fontsize=11)
A.plot(xs,[D[7,x][4] for x in xs],c='#D9822B',lw=4); A.text(16.1,D[7,16][4]+3,'all together',color='#D9822B',va='center',fontsize=12,weight='bold')
A.set_title('Tools one at a time, and all together\n(starting bricks: trees up to 7 nodes)',fontsize=12.5); Bx=fig.add_axes([.62,.56,.31,.34])
for b,c in zip(range(5,10),('#F6D2A9','#F2B872','#E8993F','#C9701B','#7F3F05')):
    X=[x for x in xs if (b,x) in D]; Bx.plot(X,[D[b,x][4] for x in X],c=c,lw=3); Bx.text(X[-1]+.12,D[b,X[-1]][4],f'{b}',color=c,va='center',fontsize=12,weight='bold')
Bx.set_title('All together, with bigger starting bricks\n(number: nodes in the biggest brick)',fontsize=12.5)
for q in (A,Bx): q.set_ylim(0 if q is A else 60,104); q.set_xlim(9,16.6); q.set_xlabel('nodes in the tree'); q.set_ylabel('trees built, % of all'); q.spines[['top','right']].set_visible(False); q.grid(alpha=.25)
fig.text(.5,.465,'The only 13-node tree not built from bricks of up to 9 nodes. It is graceful; these tools just do not reach it.',ha='center',fontsize=12.5)
P={}; cnt=[0]
def lay(v,p,d):
    ch=[w for w in a[v] if w!=p]
    if not ch: P[v]=(cnt[0],-d); cnt[0]+=1; return
    for w in ch: lay(w,v,d+1)
    P[v]=(sum(P[w][0] for w in ch)/len(ch),-d)
lay(0,-1,0); q=fig.add_axes([.04,.04,.4,.4]); q.axis('off')
for v,w in ed: q.plot(*zip(P[v],P[w]),c='#5B9BD5',lw=3,zorder=1)
for v in P: q.scatter(*P[v],s=430,c='#BCD6EE',edgecolor='black',zorder=2); q.text(*P[v],f[v],ha='center',va='center',fontsize=11,zorder=3)
q.margins(.1); r=fig.add_axes([.5,.04,.47,.4]); r.axis('off'); r.set_xlim(-.7,12.7); r.set_ylim(-.9,5.4)
for v,w in ed: x,y=f[v],f[w]; l=abs(x-y); r.add_patch(Arc(((x+y)/2,0),l,l*.8,theta1=0,theta2=180,color='#5B9BD5',lw=2)); r.text((x+y)/2,l*.4,l,ha='center',va='center',fontsize=9,bbox=dict(boxstyle='round,pad=.1',fc='white',ec='#5B9BD5'))
for v in range(n): r.scatter(v,0,s=300,c='#BCD6EE',edgecolor='black',zorder=3); r.text(v,0,v,ha='center',va='center',fontsize=10,zorder=4)
fig.savefig('figures/toolbox.png',dpi=95,facecolor='white')
