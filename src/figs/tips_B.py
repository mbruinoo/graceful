"""Picture for notes/proofs/tips_B_29dec.md: the four orders of p0, p1, p2 and the tip G as bars, and one real tree stacked
in order III beside its linear diagram, same colours. The tree is far below the theorem's sizes; its labelling is found by
a small search here and checked from the definition. Reruns from nothing."""
import itertools, os, random
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Arc
H=os.path.dirname(os.path.abspath(__file__))
C={'p0':'#5b9bd5','p1':'#f0a93b','p2':'#6fbf6f','G':'#e57373'}
# one tree: letters of the three parts of the stretch (root end first), and a tip G (a star with 3 leaves, joined by a leaf)
cands=[(a,b,c) for k in (2,3) for a in itertools.product((0,1,2,3),repeat=2) for b in itertools.product((0,1,2,3),repeat=2) for c in itertools.product((1,2,3),repeat=k)]
random.seed(5); random.shuffle(cands)
for W in cands:
    parts={'p0':list(W[0]),'p1':list(W[1]),'p2':list(W[2])}
    if sum(x+1 for p in parts.values() for x in p)>18: continue
    E=[]; blk=[]; spine=[]; grp=[]
    def add(b): blk.append(b); return len(blk)-1
    for b in ('p0','p1','p2'):
        for l in parts[b]:
            v=add(b); g=[v]
            if spine: E.append((spine[-1],v))
            spine.append(v)
            if l:
                m=add(b); E.append((v,m)); g.append(m)
                for k in range(1,l): x=add(b); E.append((m,x)); g.append(x)
            grp.append(g)
    u=add('G'); c=add('G'); E+=[(spine[-1],u),(u,c)]; leaves=[add('G'),add('G')]; E+=[(c,x) for x in leaves]
    n=len(blk)
    adj=[[] for _ in range(n)]
    for a,b in E: adj[a].append(b); adj[b].append(a)
    col=[-1]*n; col[0]=0; q=[0]
    for v in q:
        for w in adj[v]:
            if col[w]<0: col[w]=1-col[v]; q.append(w)
    order=['G','p2','p0','p1']           # arrangement III, from the bottom of the line
    below={}; acc=[0,0]; total=0; M=[]
    for b in order:
        below[b]=tuple(acc)
        for v in range(n):
            if blk[v]==b: acc[col[v]]+=1; total+=1
        M.append(total)
    def labellings(b):
        """every alpha-labelling in places of the block, raised to its place on the line"""
        vs=[v for v in range(n) if blk[v]==b]; es=[(x,y) for x,y in E if blk[x]==b and blk[y]==b]
        side=[[v for v in vs if col[v]==k] for k in (0,1)]
        out=[]
        for a in itertools.permutations(range(len(side[0]))):
            for d in itertools.permutations(range(len(side[1]))):
                pl=dict(zip(side[0],a)); pl.update(zip(side[1],d))
                s=sorted(pl[x]+pl[y] for x,y in es)
                if s==list(range(len(vs)-1)): out.append({v:pl[v]+below[b][col[v]] for v in vs})
        return out
    L={b:labellings(b) for b in order}
    cuts=[(x,y) for x,y in E if blk[x]!=blk[y]]
    # the table's edge for each boundary: p0-p1 takes p0|p1, p1-p2 takes p2|p0, F-G takes G|p2
    want={('p0','p1'):M[2]-1,('p1','p2'):M[1]-1,('p2','G'):M[0]-1}
    need={(x,y):want[(blk[x],blk[y])] for x,y in cuts}
    random.seed(1)
    def search():
        idx={b:list(range(len(L[b]))) for b in order}
        for b in order: random.shuffle(idx[b])
        def rec(i,f):
            if i==len(order): return f
            for j in idx[order[i]]:
                g=dict(f); g.update(L[order[i]][j])
                if all(g[x]+g[y]==need[(x,y)] for x,y in cuts if x in g and y in g):
                    r=rec(i+1,g)
                    if r: return r
        return rec(0,{})
    pl=search()
    if pl: break
assert pl, 'no labelling'
s0=col.count(0)
f={v:(s0-1-pl[v] if col[v]==0 else s0+pl[v]) for v in range(n)}
assert sorted(f.values())==list(range(n)) and sorted(abs(f[a]-f[b]) for a,b in E)==list(range(1,n))   # graceful
assert all((f[a]<s0)!=(f[b]<s0) for a,b in E)                                                          # alpha

fig=plt.figure(figsize=(18,13))
# top: the scheme
ax=fig.add_axes([0.02,0.55,0.96,0.40]); ax.axis('off')
rows=[('I   root low',[('p0',2),('p1',5),('G',3)]),('II   root lower middle',[('p0',3),('p1',1.3),('p2',3),('G',2.7)]),
      ('III   root upper middle',[('G',3),('p2',3),('p0',1.3),('p1',2.7)]),('IV   root near the top',[('p2',2.6),('G',2.6),('p0',3.6),('p1',1.2)])]
for r,(nm,bl) in enumerate(rows):
    y=-r*1.35; x=0
    ax.text(-.25,y+.3,nm,ha='right',va='center',fontsize=18)
    for b,w in bl:
        ax.add_patch(Rectangle((x,y),w,.6,fc=C[b],ec='white',lw=3)); ax.text(x+w/2,y+.3,'the tip G' if b=='G' else b,ha='center',va='center',fontsize=16)
        if b=='p0': ax.plot([x+w,x+w],[y-.12,y+.72],color='#c0392b',lw=4)
        x+=w
ax.text(0,1.0,'bottom of the line',fontsize=14); ax.text(10,1.0,'top of the line',fontsize=14,ha='right')
ax.set_xlim(-3.4,10.2); ax.set_ylim(-4.3,1.35)
ax.set_title('The four orders of the blocks (red mark: the root, on top of p0)',fontsize=20)
# bottom left: the tree
ax=fig.add_axes([0.01,0.03,0.33,0.43]); ax.set_aspect('equal'); ax.axis('off')
pos={}
for i,g in enumerate(grp):
    for j,v in enumerate(g): pos[v]=(i,-j if j<2 else -j)
k=len(grp); pos[u]=(k,0); pos[c]=(k+1,0); pos[leaves[0]]=(k+1.6,.7); pos[leaves[1]]=(k+1.6,-.7)
for a,b in E:
    same=blk[a]==blk[b]; ax.plot(*zip(pos[a],pos[b]),color=C[blk[a]] if same else 'black',lw=4 if same else 2.6,ls='-' if same else (0,(2,1.2)),zorder=1)
for v in range(n):
    if v==0: ax.scatter(*pos[v],s=800,color='none',edgecolor='#c0392b',lw=3,zorder=2)
    ax.scatter(*pos[v],s=430,color=C[blk[v]],edgecolor='black',zorder=3); ax.text(*pos[v],f[v],ha='center',va='center',fontsize=11,fontweight='bold',zorder=4)
ax.set_xlim(-.6,k+2.2); ax.set_ylim(-3,2)
ax.set_title(f'One real tree of {n} nodes, order III',fontsize=18)
# bottom right: linear diagram
ax=fig.add_axes([0.36,0.03,0.63,0.43]); ax.axis('off')
at={x:v for v,x in f.items()}
for a,b in E:
    p,q=sorted((f[a],f[b])); same=blk[a]==blk[b]
    ax.add_patch(Arc(((p+q)/2,0),q-p,(q-p)*.62,theta1=0,theta2=180,color=C[blk[a]] if same else 'black',lw=2.8 if same else 2.4,ls='-' if same else (0,(3,1.6))))
for x in range(n):
    v=at[x]
    if v==0: ax.scatter(x,0,s=750,color='none',edgecolor='#c0392b',lw=3,zorder=2)
    ax.scatter(x,0,s=400,color=C[blk[v]],edgecolor='black',zorder=3); ax.text(x,0,x,ha='center',va='center',fontsize=10,fontweight='bold',zorder=4)
ax.set_xlim(-.8,n-.2); ax.set_ylim(-1.5,(n-1)*.31+.5)
ax.set_title('Its linear diagram: same colours, dotted edges join two blocks',fontsize=18)
fig.savefig(H+'/../../figures/tips_B.png',dpi=95,facecolor='white')
print('n',n,'ok; labellings per block',{b:len(L[b]) for b in order})
