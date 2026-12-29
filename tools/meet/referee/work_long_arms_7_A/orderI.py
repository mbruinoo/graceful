# Referee A: page five's "end places" WITHOUT a colour condition. Page two's order I (blocks G,U,Y,A), used when
# o(X) >= r(Y)+4, already puts the far end of G on any low place, as order II does otherwise.
import random, itertools
from build import *
def tree(w,col0):       # adjacency in build.py's node order; returns colours, edges, first and last spine node
    col=[];E=[];prev=None;sp=[];side=col0
    for ch in w:
        v=len(col);col.append(side)
        if prev is not None:E.append((prev,v))
        prev=v;sp.append(v);l=int(ch)
        if l:
            m=len(col);col.append(side^1);E.append((v,m))
            for _ in range(l-1): E.append((m,len(col)));col.append(side)
        side^=1
    return col,E,sp
def tiny(c):            # U = u(colour 0) + first letter c of X: all alpha labellings with page two's requirements
    col,E,sp=tree('0'+c,0);n=len(col);n0=col.count(0)
    for p0 in itertools.permutations(range(n0)):
        for p1 in itertools.permutations(range(n-n0)):
            it=[iter(p0),iter(p1)];pl=[next(it[k]) for k in col]
            s=sorted(pl[a]+pl[b] for a,b in E)
            if s!=list(range(n-1)):continue
            u,x=sp[0],sp[1]; d=pl[u]; p=n0-1-pl[u]; 
            if d in(0,1) and p in(0,1) and pl[x]==(n-n0)-1: return col,E,sp,pl
    return None
rng=random.Random(7);done=0;no=[c for c in '0123' if not tiny(c)];print('letters with no tiny labelling:',no)
def stretch(n,bias):
    bias=max(-n//8,min(n//8,bias))
    while True:
        w=word(n,bias,rng,rng.random()<.5)
        if mixed(w) and mixed(w[1:]):return w
while done<60:
    g=stretch(rng.randrange(40,300),rng.randrange(-15,16));x=stretch(rng.randrange(60,400),rng.randrange(-40,41));y=stretch(rng.randrange(33,200),rng.randrange(-25,26))
    # G is read from u outwards; X, Y likewise
    oX=sides(x)[1];rY=sides(y)[0]
    if not oX>=rY+4 or x[0] in no:continue
    ucol,uE,usp,upl=tiny(x[0]);A=x[1:]
    d=upl[usp[0]];p=ucol.count(0)-1-d
    gs=sides(g);gfar=gs[(len(g)-1)&1];t=rng.choice((0,1,2,5,6,gfar-6,rng.randrange(gfar-5)))
    # G: near end (colour 1) on depth d, far end on place t
    lg=oracle(g,gs[0]-1-d,t)
    a_s=sides(A);ya=sides(y)
    la=oracle(A,rY,[1,a_s[(len(A)-1)&1]-2][0]); ly=oracle(y,p,6)
    colG,EG,spG=tree(g,1);colA,EA,spA=tree(A,0);colY,EY,spY=tree(y,1)
    blocks=[(colG,EG,lg),(ucol,uE,upl),(colY,EY,ly),(colA,EA,la)]
    col=[];E=[];lab=[];below=[0,0];offs=[]
    for c,e,l in blocks:
        off=len(col);offs.append(off);col+=c;E+=[(a+off,b+off) for a,b in e];lab+=[l[i]+below[c[i]] for i in range(len(c))]
        below=[below[0]+c.count(0),below[1]+c.count(1)]
    g0,u0,y0,a0=offs; u=u0+usp[0]
    E+=[(u,g0+spG[0]),(u,y0+spY[0]),(u0+usp[1],a0+spA[0])]
    check(col,lab,E); assert lab[g0+spG[-1]]==t; done+=1
    if done%10==0: print(done,flush=True)
print('order I: %d trees right, far end of G on the asked place'%done)
