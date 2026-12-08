# leangif.py : the 40-vertex build (same tree as targetgif.py) beside the Lean code that checks it
# (lean/Walk40.lean, lines shown verbatim); the lines used by the current move are highlighted.
import sys, math; sys.path.insert(0,'..')
import recipe
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Rectangle
from PIL import Image
import io
sizes=[4,1,6,2,3,5,2,3,3]; beta=1
lab,E,leaves=recipe.simulate(sizes,beta)
p,bot,top,steps=recipe.walk(sizes,beta)
word=open('word.txt').read().split()
LEAN=open('/home/user/graceful/lean/Walk40.lean').read().split('\n')
i0=next(i for i,l in enumerate(LEAN) if l.startswith('/-- Lemma IC: the gap'))
i1=next(i for i,l in enumerate(LEAN) if '| .Vm  =>' in l)
code=LEAN[i0:i1+1]
def rng(a,b):
    x=next(i for i,l in enumerate(code) if l.startswith(a)); y=next(i for i,l in enumerate(code) if i>=x and b in l); return set(range(x,y+1))
USABLE=rng('def usable','then some r'); FEED=rng('def feed','ok := s.ok'); 
LINE={w:next(i for i,l in enumerate(code) if f'| .{w}' in l) for w in ('top','Hp','Hm','Vp','Vm')}
nb=sorted([v for v in lab if ('c',v) in E],key=lambda v:lab[v])
order=['c']+nb+leaves
kids={v:[b for a,b in E if a==v] for v in nb}
arr=sorted(nb,key=lambda v:(hash(str(v))%97, str(v)))
import hashlib
arr=sorted(nb,key=lambda v:hashlib.md5(str(v).encode()).hexdigest())
wts=[max(len(kids[v]),1)+0.8 for v in arr]; tot=sum(wts); pos={'c':(0,0)}; ang=math.pi/2
for v,w in zip(arr,wts):
    span=2*math.pi*w/tot; mid=ang+span/2
    pos[v]=(math.cos(mid),math.sin(mid)); ks=kids[v]; n=len(ks)
    for j,k in enumerate(ks):
        a=mid+(j-(n-1)/2)*min(span*0.8/max(n,1),0.32); pos[k]=(1.85*math.cos(a),1.85*math.sin(a))
    ang+=span
BLUE,RED,YEL,GH='#30638e','#d1495b','#edae49','#c9ced6'
M=len(E); frames=[]
for step in range(2,len(order)+1):
    present=order[:step]; new=present[-1] if step>2 else None; mvi=step-3   # index into word (-1 = first edge)
    rank={v:i for i,v in enumerate(sorted(present,key=lambda v:lab[v]))}
    edges=[(a,b) for a,b in E if a in rank and b in rank]; mm=len(edges)
    assert sorted(abs(rank[a]-rank[b]) for a,b in edges)==list(range(1,mm+1))
    fig=plt.figure(figsize=(15,9.4)); fig.patch.set_facecolor('white')
    axT=fig.add_axes([0.01,0.40,0.47,0.55]); axB=fig.add_axes([0.02,0.02,0.46,0.36]); axC=fig.add_axes([0.50,0.02,0.49,0.94])
    axT.set_xlim(-2.15,2.15); axT.set_ylim(-2.15,2.15); axT.set_aspect('equal'); axT.axis('off')
    for a,b in E: axT.plot([pos[a][0],pos[b][0]],[pos[a][1],pos[b][1]],color=GH,lw=1.1,zorder=0,alpha=0.6)
    for v in pos: axT.plot(*pos[v],'o',color=GH,ms=10,zorder=0,alpha=0.6)
    for a,b in edges:
        isnew=new in (a,b); axT.plot([pos[a][0],pos[b][0]],[pos[a][1],pos[b][1]],color=RED if isnew else BLUE,lw=2.8 if isnew else 1.2,zorder=1)
    for v,l in rank.items():
        c=RED if v==new else (YEL if v=='c' else BLUE)
        axT.plot(*pos[v],'o',color=c,ms=13.5,zorder=2); axT.text(*pos[v],str(l),ha='center',va='center',fontsize=7,color='white',zorder=3,fontweight='bold')
    axT.set_title(f"{mm+1} of {M+1} vertices built   (grey = the target shape)",fontsize=12)
    axB.set_xlim(-1,M+1); axB.set_ylim(-2.6,M/2+1); axB.set_aspect('equal'); axB.axis('off'); axB.plot([0,mm],[0,0],color='#999',lw=1)
    for a,b in edges:
        u,v=sorted((rank[a],rank[b])); isnew=new in (a,b)
        axB.add_patch(Arc(((u+v)/2,0),v-u,v-u,theta1=0,theta2=180,color=RED if isnew else BLUE,lw=2.6 if isnew else 0.9))
    for v,l in rank.items():
        c=RED if v==new else (YEL if v=='c' else BLUE); axB.plot(l,0,'o',color=c,ms=5.5); axB.text(l,-1.5,str(l),ha='center',va='center',fontsize=5.5)
    axB.text(M/2,M/2+0.1,f"bracket lengths 1..{mm}, each used once",ha='center',fontsize=10,color='#444')
    # code panel
    axC.set_xlim(0,1); axC.set_ylim(0,1); axC.axis('off')
    axC.add_patch(Rectangle((0,0),1,1,color='#f6f7f9',zorder=0))
    axC.text(0.02,0.975,"lean/Walk40.lean  (Lean 4, checked: every step legal and graceful)",fontsize=10.5,color='#333',va='center',fontweight='bold')
    mv=word[mvi] if mvi>=0 else None
    strong={LINE[mv]} if mv else set(); soft=(USABLE|FEED) if mv and mv!='top' else set()
    y0=0.94; dy=0.0205
    for i,l in enumerate(code):
        y=y0-i*dy
        if i in strong: axC.add_patch(Rectangle((0.01,y-dy/2),0.98,dy,color='#f6c9cf',zorder=1))
        elif i in soft: axC.add_patch(Rectangle((0.01,y-dy/2),0.98,dy,color='#dce9f5',zorder=1))
        axC.text(0.02,y,l,fontsize=8.6,family='monospace',va='center',color='#111' if (i in strong or i in soft or not mv) else '#777',zorder=2)
    yw=y0-len(code)*dy-0.035
    axC.text(0.02,yw,"def word : List Move :=",fontsize=8.6,family='monospace',va='center',color='#111')
    per=13
    for j,w in enumerate(word):
        x=0.04+(j%per)*0.072; y=yw-0.03-(j//per)*0.027
        if j==mvi: axC.add_patch(Rectangle((x-0.006,y-0.012),0.066,0.024,color='#f6c9cf',zorder=1))
        axC.text(x,y,'.'+w,fontsize=8.6,family='monospace',va='center',color='#111' if j<=mvi else '#999',zorder=2)
    msg="start: one edge 0–1" if mv is None else (f"move {mvi+1} of {len(word)}:  .{mv}")
    axC.text(0.02,0.012,msg,fontsize=12,color=RED,fontweight='bold',va='center')
    buf=io.BytesIO(); fig.savefig(buf,dpi=72); plt.close(fig); buf.seek(0); frames.append(Image.open(buf).convert('P',palette=Image.ADAPTIVE))
dur=[1500]+[650]*(len(frames)-2)+[5000]
frames[0].save('lean_build40.gif',save_all=True,append_images=frames[1:],duration=dur,loop=0)
frames[25].save('mid.png'); print(len(frames),'frames')
