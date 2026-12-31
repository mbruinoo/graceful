"""Picture for BELOW_ROOT.md: a spider with three legs built in rows; its branch node makes the rows grow from 3 to 9 numbers.  Checked before drawing."""
import sys,random,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','blurred'))
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, collections
from matplotlib.patches import Arc
import below_root as B
class F(B.W):
    def bring(s,pos,side=None): pass
def part2(n):
    t=F(B.M(2),n,3000);t.t[4]=t.strand('z2');t.plain(t.M.P);return t
def make(seed):
    r=random.Random(seed);B.RND=r;B.SIDE=collections.defaultdict(int)
    b=F(B.M(1),0,3000);b.t[1]=b.strand('z');b.plain(b.M.P)
    if r.random()<.5: b.plain(b.M.P)
    v=(b.F,b.A[b.side]+1,b.side);b.grow(3,['v'],3,[[]],[[]],['l'],True)
    for _ in range(r.randrange(3)): b.plain(b.dirs([r.choice((1,-1)) for _ in range(2)]))
    t=part2(0)
    if t.side!=b.side: t=part2(1)
    A,A_,C,C_=b.A[b.side],b.A[1-b.side],t.A[t.side],t.A[1-t.side];E=[(int(x),int(y)) for x,y in zip(b.lo[:b.F],b.hi[:b.F])]
    for x,y in zip(t.lo[:t.F],t.hi[:t.F]):
        x,y=int(x),int(y);E.append((A+C+8-x,A_+C_-1-y) if b.side==0 else (A_+C_-1-x,A+C+8-y))
    N=len(E);G=[(x,N-y) for x,y in E];ad=collections.defaultdict(list)
    for x,y in G: ad[x].append(y);ad[y].append(x)
    seen={0:0};st=[0]
    while st:
        x=st.pop()
        for y in ad[x]:
            if y not in seen: seen[y]=seen[x]+1;st.append(y)
    ok=len(seen)==N+1 and sorted(ad)==list(range(N+1)) and sorted(y-x for x,y in G)==list(range(1,N+1)) and sorted(len(a) for a in ad.values() if len(a)!=2)==[1,1,1,3]
    return ok,N,G,ad
for seed in range(10**5):
    ok,N,G,ad=make(seed)
    if ok: break
c=next(x for x in ad if len(ad[x])==3);col={c:'#222'};C=['#c0392b','#2a6fbb','#2f8f6b'];legs=[]
for i,x in enumerate(ad[c]):
    p,l=c,[x]
    while len(ad[x])==2: p,x=x,next(y for y in ad[x] if y!=p);l.append(x)
    legs.append(l)
    for y in l: col[y]=C[i]
row={0:0};st=[0]                                                  # rows from the sizes: the first number of row 0 is 0
while st:
    x=st.pop()
    for y in ad[x]:
        if y not in row: row[y]=None;st.append(y)
low=sorted(x for x in ad if x<=max(a for a,_ in G));sizes=[];
import itertools
# rows: consecutive blocks, by turns low and high; a new row begins where an edge leads to the row before
seq=[[0]];lo,hi=1,N;lown=len(low)
b0=[1,2,3]+[3]*0
def layout():
    """levels by the rule: row r+1 = all numbers joined to row r and not in row r-1"""
    R=[{0}];used={0}
    while len(used)<N+1:
        n={y for x in R[-1] for y in ad[x]}-used
        ext=range(min(n),max(n)+1);n=set(ext)-used;R.append(n);used|=n
    return R
R=layout();assert all(any(abs(i-j)==1 for i in[next(k for k,s in enumerate(R) if x in s)] for j in[next(k for k,s in enumerate(R) if y in s)]) for x,y in G)
pos={}
for i,s in enumerate(R):
    s=sorted(s,reverse=min(s)>=lown)
    for j,x in enumerate(s): pos[x]=(j-(len(s)-1)/2,-i)
print('N',N,'branch node',c,'legs',[len(l) for l in legs],'rows',[len(s) for s in R])
def ec(x,y): return col[y] if x==c else col[x]
fig=plt.figure(figsize=(14,13));g=fig.add_gridspec(2,2,height_ratios=[2.5,1],width_ratios=[1.5,1]);a=fig.add_subplot(g[0,0]);t=fig.add_subplot(g[0,1]);d=fig.add_subplot(g[1,:])
for x,y in G: a.plot(*zip(pos[x],pos[y]),color=ec(x,y),lw=1.5)
for x in pos: a.plot(*pos[x],'o',ms=17 if x==c else 14,color=col[x],zorder=3);a.text(*pos[x],str(x),color='w',ha='center',va='center',fontsize=7,zorder=4)
for i,s in enumerate(R): a.text(-6.3,-i,'%d'%len(s),fontsize=9,va='center',color='#666')
a.text(-6.3,1,'numbers\nin the row',fontsize=9,color='#666',ha='center');a.set_title('1. In rows: the black node has three edges, and the rows grow from it on',fontsize=12);a.set_xlim(-7.2,5)
import math
for i,l in enumerate(legs):
    q=[(0,0)]+[(1+n//8*1.1,(1 if n//8%2==0 else -1)*(n%8-3.5)*.42+0) for n in range(len(l))]
    q=[(x,y-3.8*(i-1)) if (x,y)!=(0,0) else (x,y) for x,y in q];t.plot(*zip(*q),color=C[i],lw=1.5)
    for x,(X,Y) in zip(l,q[1:]): t.plot(X,Y,'o',ms=11,color=C[i],zorder=3);t.text(X,Y,str(x),color='w',ha='center',va='center',fontsize=6,zorder=4)
t.plot(0,0,'o',ms=17,color='#222',zorder=3);t.text(0,0,str(c),color='w',ha='center',va='center',fontsize=8,zorder=4);t.set_title('2. The same tree: legs of %d, %d and %d nodes'%tuple(len(l) for l in legs),fontsize=12)
for x,y in G: d.add_patch(Arc(((x+y)/2,0),y-x,(y-x)*.62,theta1=0,theta2=180,color=ec(x,y),lw=1))
for x in ad: d.plot(x,0,'o',ms=8 if x==c else 4,color=col[x],zorder=3)
for x in range(0,N+1,10): d.text(x,-2.6,str(x),ha='center',fontsize=9)
d.set_xlim(-1,N+1);d.set_ylim(-4,N*.32);d.set_title('3. Its linear diagram: edges of length 1 to %d, once each'%N,fontsize=12)
for z in(a,t,d): z.axis('off')
fig.tight_layout();fig.savefig('figures/below_root.png',dpi=110)
