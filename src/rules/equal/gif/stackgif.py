# stackgif.py : a core tree with a graceful labelling (attachment vertex v at 0), then rings of 2t+1 legs of a common
# length L stacked on v (BLOCK(t, L) of ../rule_equal.py), grown and shrunk.  Every frame is checked from the
# definition: labels 0..m all different, edge lengths 1..m each once.
import sys, math, itertools; sys.path.insert(0,'..')
from rule_equal import block, labels
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from PIL import Image
import io
CORE=[(0,1),(1,2),(1,3),(0,4),(4,5),(5,6),(4,7),(0,8),(8,9),(8,10)]      # ids; vertex 0 is the attachment vertex
t0=len(CORE)
lab=None
for perm in itertools.permutations(range(1,t0+1)):
    L=(0,)+perm
    if len({abs(L[a]-L[b]) for a,b in CORE})==t0: lab=L; break
assert lab, 'no graceful labelling with vertex 0 at label 0'
core_edges=[(lab[a],lab[b]) for a,b in CORE]                               # in labels
def tree(rings):
    """rings = list of leg lengths; returns edges (labels), and legs per ring as label paths from 0"""
    E=list(core_edges); t=t0; out=[]
    for Lr in rings:
        legs=[labels(l) for l in block(t,Lr)]; out.append(legs)
        for p in legs:
            prev=0
            for x in p: E.append((prev,x)); prev=x
        t+=(2*t+1)*Lr
    m=len(E); assert m==t
    assert sorted({x for e in E for x in e})==list(range(m+1)), 'labels'
    assert sorted(abs(a-b) for a,b in E)==list(range(1,m+1)), 'lengths'
    return E,out
# core layout: radial tree below the centre
adj={}
for a,b in core_edges: adj.setdefault(a,[]).append(b); adj.setdefault(b,[]).append(a)
cpos={0:(0,0)}
def leaves(v,p): 
    ch=[w for w in adj[v] if w!=p]; return 1 if not ch else sum(leaves(w,v) for w in ch)
def place(v,p,a0,a1,d):
    ch=[w for w in adj[v] if w!=p]; tot=sum(leaves(w,v) for w in ch); a=a0
    for w in ch:
        span=(a1-a0)*leaves(w,v)/tot; mid=a+span/2
        cpos[w]=(0.42*d*math.cos(mid),0.42*d*math.sin(mid)); place(w,v,a,a+span,d+1); a+=span
place(0,None,math.radians(215),math.radians(325),1)
COL=['#30638e','#d1495b','#2a9d8f']; DARK='#1d3557'
def frame(rings,title):
    E,rl=tree(rings); m=len(E)
    fig=plt.figure(figsize=(9,10.2)); fig.patch.set_facecolor('white')
    ax=fig.add_axes([0.02,0.30,0.96,0.64]); ax.set_xlim(-3.6,3.6); ax.set_ylim(-1.7,3.6); ax.set_aspect('equal'); ax.axis('off')
    nring=len(rl)
    for ri,legs in enumerate(rl):
        k=len(legs); a0,a1=math.radians(-28),math.radians(208); off=(a1-a0)/(2*85)*ri*0.5
        small=k>30
        for i,p in enumerate(legs):
            th=a0+off+(a1-a0)*(i+0.5)/k; prev=(0,0)
            for j,x in enumerate(p):
                R=1.0+0.55*j if ri==0 else 0.78+0.55*j
                q=(R*math.cos(th),R*math.sin(th))
                ax.plot([prev[0],q[0]],[prev[1],q[1]],color=COL[ri],lw=0.5 if small else 1.0,zorder=1,alpha=0.9)
                ax.plot(*q,'o',color=COL[ri],ms=2.2 if small else 9,zorder=2)
                if not small and m<=80: ax.text(*q,str(x),ha='center',va='center',fontsize=5.5,color='white',zorder=3,fontweight='bold')
                prev=q
    for a,b in core_edges: ax.plot([cpos[a][0],cpos[b][0]],[cpos[a][1],cpos[b][1]],color=DARK,lw=1.8,zorder=4)
    for v,q in cpos.items():
        ax.plot(*q,'o',color='#edae49' if v==0 else DARK,ms=13,zorder=5); ax.text(*q,str(v),ha='center',va='center',fontsize=7,color='white',zorder=6,fontweight='bold')
    ax.set_title(title,fontsize=13)
    ax.text(0,-1.62,f"{m+1} vertices   ·   labels 0..{m} all different   ·   edge lengths 1..{m} each used once  (checked)",ha='center',fontsize=10,color='#333')
    ab=fig.add_axes([0.03,0.01,0.94,0.27]); ab.set_xlim(-2,m+2); ab.set_ylim(-0.03*m-1,m/2+1); ab.axis('off')
    ringof={}
    for ri,legs in enumerate(rl):
        for p in legs:
            prev=0
            for x in p: ringof[(prev,x)]=ri; prev=x
    for a,b in E:
        u,v=sorted((a,b)); c=COL[ringof[(a,b)]] if (a,b) in ringof else DARK
        ab.add_patch(Arc(((u+v)/2,0),v-u,v-u,theta1=0,theta2=180,color=c,lw=0.45 if m>80 else 0.9,alpha=0.85))
    ab.plot([0,m],[0,0],color='#999',lw=0.8)
    buf=io.BytesIO(); fig.savefig(buf,dpi=72); plt.close(fig); buf.seek(0); return Image.open(buf).convert('P',palette=Image.ADAPTIVE)
kA=2*t0+1
seq=[([], "the core: an 11-vertex tree, graceful, attachment vertex at 0")]
for L in (1,2,3,4): seq.append(([L], f"+ {kA} legs of length {L} on the yellow vertex"))
for L in (3,2): seq.append(([L], f"shrink the legs back to length {L}"))
tB=t0+kA*2; kB=2*tB+1
for L in (1,2,3): seq.append(([2,L], f"+ a second ring: {kB} more legs of length {L}"))
for L in (2,1): seq.append(([2,L], f"shrink the second ring to length {L}"))
seq.append(([2], "remove the second ring")); seq.append(([1], "shrink the first ring")); seq.append(([], "back to the core: its labels never changed"))
frames=[frame(r,tt) for r,tt in seq]
dur=[1600]+[480]*(len(frames)-2)+[2200]; dur[9]=1500
frames[0].save('stack.gif',save_all=True,append_images=frames[1:],duration=dur,loop=0)
frames[4].save('f4.png'); frames[9].save('f9.png')
print('core labels',lab,'| frames',len(frames),'| largest', tree([2,3])[0].__len__()+1,'vertices')
