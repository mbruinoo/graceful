"""Animation of the clone lemma (README section 29) on an 8-dot graceful line.
Run: python3 clone_anim.py   (needs matplotlib, Pillow) -> clone.gif
Tree: root 0 with leaf children 1, 2; child 3 with leaves 4, 5; child 6 with leaf 7.
"""
import itertools, json
def lens(pos,E): return sorted(abs(pos[a]-pos[b]) for a,b in E)
def graceful(pos,E): return lens(pos,E)==list(range(1,len(pos)))
def clean(pos,E,D):
    # E list of (leaf_or_child,parent) edges as vertex pairs; D set of leaf vertices
    br={}
    for a,b in E: br[(a,b)]=(min(pos[a],pos[b]),max(pos[a],pos[b]))
    dl={d:[abs(pos[a]-pos[b]) for a,b in E if d in(a,b)][0] for d in D}
    for (a,b),(lo,hi) in br.items():
        L=hi-lo
        c=sum(1 for d in D if lo<pos[d]<hi)
        r=sum(1 for d in D if dl[d]<L)
        if c!=r: return False
    return True
def clone(pos,E,D):
    n=len(pos); order=sorted(pos,key=pos.get); par={}
    for a,b in E:
        for d in D:
            if d==a: par[d]=b
            if d==b: par[d]=a
    new=[];nid=n;copies={}
    for v in order:
        if v in D:
            c=nid;nid+=1;copies[v]=c
            if pos[v]<pos[par[v]]: new+= [c,v]
            else: new+=[v,c]
        else: new.append(v)
    npos={v:i for i,v in enumerate(new)}
    nE=E+[(copies[d],par[d]) for d in D]
    return npos,nE,copies
E=[(1,0),(2,0),(3,0),(4,3),(5,3),(6,0),(7,6)]
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, numpy as np, io
from PIL import Image
pos0={0:0,1:1,2:4,3:7,4:2,5:5,6:6,7:3}
D0={4,5}
p1,E1,c1=clone(pos0,E,D0); D1=D0|set(c1.values())
p2,E2,c2=clone(p1,E1,D1); D2=D1|set(c2.values())
assert graceful(p1,E1) and graceful(p2,E2) and clean(p1,E1,D1) and clean(p2,E2,D2) and clean(p2,E2,{7})
INK='#222';HI='#d1495b';NEW='#2a9d8f';GREY='#9aa0a6'
def draw(x,Ed,hi,new,alpha_new,title,sub,W=13):
    fig,ax=plt.subplots(figsize=(8,4.2),dpi=110)
    for a,b in Ed:
        if a not in x or b not in x: continue
        isnew=a in new or b in new; ishi=a in hi or b in hi
        col=NEW if isnew else HI if ishi else INK
        al=alpha_new if isnew else 1
        lo,hi_=sorted((x[a],x[b])); r=(hi_-lo)/2; t=np.linspace(0,np.pi,60)
        ax.plot(lo+r-r*np.cos(t),0.62*r*np.sin(t),color=col,lw=2.2 if (isnew or ishi) else 1.4,alpha=al)
        if abs(r*2-round(r*2))<1e-6:
            ax.text(lo+r,0.62*r+0.12,str(int(round(r*2))),ha='center',va='bottom',fontsize=9,color=col,alpha=al)
    for v,xx in x.items():
        col=NEW if v in new else HI if v in hi else INK
        ax.plot([xx],[0],'o',ms=11,color=col,alpha=alpha_new if v in new else 1,zorder=3)
        if abs(xx-round(xx))<1e-6: ax.text(xx,-0.42,str(int(round(xx))),ha='center',va='top',fontsize=10,color=GREY)
    ax.text(x[0],-1.0,'root',ha='center',fontsize=9,color=GREY)
    ax.set_xlim(-0.8,W+0.8);ax.set_ylim(-1.5,5.6);ax.axis('off')
    ax.text(-0.6,5.45,title,fontsize=14,color=INK,va='top',weight='bold')
    ax.text(-0.6,4.95,sub,fontsize=10.5,color='#555',va='top')
    buf=io.BytesIO();fig.savefig(buf,format='png',facecolor='white');plt.close(fig);buf.seek(0)
    return Image.open(buf).convert('P',palette=Image.ADAPTIVE)
frames=[];dur=[]
def hold(img,ms): frames.append(img);dur.append(ms)
def stage(pa,Ea,Da,pb,Eb,cp,n):
    # slide old dots apart, then fade copies in
    for t in np.linspace(0,1,7)[1:]:
        x={v:pa[v]+(pb[v]-pa[v])*t for v in pa}
        hold(draw(x,Ea,Da,set(),1,'Clone the pair','make room beside each red leaf…'),90)
    for t in np.linspace(0,1,6)[1:]:
        hold(draw(dict(pb),Eb,Da,set(cp.values()),t,'Clone the pair','…and drop a copy in, on the same parent'),90)
    L=sorted(abs(pb[a]-pb[b]) for a,b in Eb)
    hold(draw(dict(pb),Eb,Da|set(cp.values()),set(),1,'Still graceful: %d dots'%n,'lengths 1…%d, each once.  The star now has %d leaves, and they still come off together.'%(n-1,len(Da)*2)),2600)
hold(draw(dict(pos0),E,set(),set(),1,'A graceful picture: 8 dots','bracket lengths 1…7, each once'),2200)
hold(draw(dict(pos0),E,D0,set(),1,'A clean pair','the two red leaves come off together (neither comes off alone)'),2600)
stage(pos0,E,D0,p1,E1,c1,10)
stage(p1,E1,D1,p2,E2,c2,14)
frames[0].save('clone.gif',save_all=True,append_images=frames[1:],duration=dur,loop=0)
print(len(frames),sorted(p2.values())==list(range(14)))
