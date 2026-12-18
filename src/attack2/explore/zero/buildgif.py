# Animated builds: start from one bracket, add one leaf at a time (Lemma IC), label 0 never moves.
# Random forward builds; keep those where the 0 vertex ends deep (no leaf neighbour) with >= 3 neighbours.
import random,sys
from PIL import Image,ImageDraw,ImageFont
def moves(E,m):
    out=[]
    for g in range(1,m+2):                       # new point takes label g; old labels >= g shift up
        S=sorted(b-a for a,b in E if a<g<=b)     # brackets crossing the gap
        k=m-len(S)+1
        if S!=list(range(k,m+1)): continue
        F=[(a+(a>=g),b+(b>=g)) for a,b in E]
        for par in (g-k,g+k):
            if 0<=par<=m+1: out.append((g,par,F+[tuple(sorted((g,par)))]))
    return out
def deep3(E,m):
    adj={v:[] for v in range(m+1)}
    for a,b in E: adj[a].append(b); adj[b].append(a)
    return len(adj[0])>=3 and all(len(adj[c])>1 for c in adj[0])
def build(n,rng):
    while True:
        E=[(0,1)]; hist=[(None,None,E)]
        for m in range(1,n-1):
            mv=moves(E,m)
            if not mv: break
            g,par,E=rng.choice(mv); hist.append((g,par,E))
        else:
            if deep3(E,n-1): return hist
def frame(hist,i,n,title,W=1000,H=520):
    g,par,E=hist[i]; im=Image.new('RGB',(W,H),'white'); d=ImageDraw.Draw(im)
    try: f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',20); fb=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22)
    except: f=fb=ImageFont.load_default()
    U=(W-120)/(n-1); X=lambda v:60+v*U; y=H-70; m=len(E)
    d.text((20,14),title,fill='#222',font=fb)
    d.text((20,46),'step %d of %d'%(i,len(hist)-1)+('' if g is None else ':  gap opens, new point = %d, hangs on %d'%(g,par)),fill='#444',font=f)
    d.line((X(0)-20,y,X(m)+20,y),fill='#999')
    for a,b in sorted(E,key=lambda e:e[0]-e[1]):
        new=g is not None and (a,b)==tuple(sorted((g,par))); cross=g is not None and a<g<b
        col='#1f7a4d' if new else ('#3b82c4' if cross else '#555'); h=(b-a)*(H-170)/(n-1)
        d.arc((X(a),y-h,X(b),y+h),180,360,fill=col,width=5 if new else 3)
    for v in range(m+1):
        col='#c0392b' if v==0 else ('#1f7a4d' if v==g else '#222'); r=10 if v in (0,g) else 6
        d.ellipse((X(v)-r,y-r,X(v)+r,y+r),fill=col); d.text((X(v)-6,y+18),str(v),fill=col,font=f)
    d.text((20,H-24),'red: label 0, never moves   green: new point   blue: brackets crossing it, each grows by one',fill='#666',font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15) if f!=fb else f)
    return im
rng=random.Random(int(sys.argv[2]) if len(sys.argv)>2 else 7)
frames=[];dur=[]
for n in (7,10,13,13):
    h=build(n,rng)
    print(n,h[-1][2])
    for i in range(len(h)):
        frames.append(frame(h,i,n,'%d vertices, one leaf at a time'%n)); dur.append(450)
    dur[-1]=2500
frames[0].save(sys.argv[1],save_all=True,append_images=frames[1:],duration=dur,loop=0,optimize=True)
