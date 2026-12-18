# Draws notes/img/stuck_pairs.svg: legs of 3; every stuck placement reachable leg by leg from the zigzag (4 and 5 legs)
# next to the extendable placement of the same size sharing the most brackets with it.  Legs coloured by order of
# arrival.  Under an extendable placement, ticks mark gaps that receive a new label in at least one valid insert.
#   python3 stuckpairs.py     (run from this folder; about a minute)
import sys
sys.argv=['x','3','0']
src=open('stuck.py').read().split("zig=tuple")[0]
exec(src)
L=3
zig=tuple((L-i//2) if i%2==0 else (i+1)//2 for i in range(L))
levels={1:[(zig,)]}
for k in range(2,6): levels[k]=sorted(set(g for f in levels[k-1] for g in inserts(f)))
def br(f):
    s=set()
    for l in f:
        prev=0
        for v in l: s.add((min(prev,v),max(prev,v))); prev=v
    return s
def gaps(f,ins):
    m=sum(len(l) for l in f); out=set()
    for g in ins:
        new=sorted(g[-1]); # gap index = number of old labels below the new label
        for t,v in enumerate(new): out.add(v-t-1)
    return out
pairs=[]
for k in (4,5):
    info=[(f,inserts(f)) for f in levels[k]]
    ext=[(f,i) for f,i in info if i]; st=[f for f,i in info if not i]
    for s in st:
        e=max(ext,key=lambda fi:len(br(s)&br(fi[0])))
        pairs.append((k,s,e[0],gaps(e[0],e[1]),len(br(s)&br(e[0])),len(e[1])))
    print(k,'legs:',len(info),'placements,',len(st),'stuck')
col=['#c0392b','#2471a3','#1e8449','#b9770e','#7d3c98']
U=22; X0=30; CW=X0*2+15*U+20; out=[]; y=30
out.append('<text x="%d" y="18" font-size="14" font-weight="bold">stuck: no further leg of 3 fits</text><text x="%d" y="18" font-size="14" font-weight="bold">can take another leg (ticks: gaps a new label can use)</text>'%(X0,CW+X0))
def draw(f,x0,y,ticks=None):
    m=sum(len(l) for l in f); o=[]
    o.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#888"/>'%(x0,y,x0+m*U,y)); lab={0:'#222'}
    for k,l in enumerate(f):
        prev=0
        for v in l:
            a,b=sorted((prev,v)); rx=(b-a)*U/2
            o.append('<path d="M %g %d A %g %g 0 0 1 %g %d" fill="none" stroke="%s" stroke-width="1.6"/>'%(x0+a*U,y,rx,rx*0.55,x0+b*U,y,col[k])); prev=v; lab[v]=col[k]
    for v in range(m+1):
        o.append('<circle cx="%g" cy="%d" r="3" fill="%s"/><text x="%g" y="%d" font-size="10" text-anchor="middle" fill="%s">%d</text>'%(x0+v*U,y,lab[v],x0+v*U,y+13,lab[v],v))
    for g in (ticks or []):
        o.append('<path d="M %g %d l -4 7 l 8 0 z" fill="#444"/>'%(x0+g*U+U/2,y+17))
    return ''.join(o)
for k,s,e,tk,sh,ni in pairs:
    h=3*k*U*0.55/2+22; y+=h
    out.append(draw(s,X0,y)); out.append(draw(e,CW+X0,y,tk))
    out.append('<text x="%d" y="%d" font-size="10" fill="#555">shares %d of %d brackets; %d way%s to add a leg</text>'%(CW+X0,y+36,sh,3*k,ni,'' if ni==1 else 's'))
    y+=46
open('../../../../notes/img/stuck_pairs.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="sans-serif"><rect width="100%%" height="100%%" fill="white"/>%s</svg>'%(2*CW,y,''.join(out)))
for k,s,e,tk,sh,ni in pairs: print(k,'stuck',s,'| ext',e,'gaps',sorted(tk),'shared',sh,'inserts',ni)
