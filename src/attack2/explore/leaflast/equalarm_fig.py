# Draws notes/img/equal_legs_build.svg: the equal-leg labelling F(3,r), r = 1..4, on the bracket line.
import sys
sys.path.insert(0,'src/attack2/explore/leaflast')
L=3; R=4; U=44; X0=40
col=['#c0392b','#2471a3','#1e8449','#b9770e']
def rho(L):
    lo,hi,o=1,L,[]
    for j in range(L):
        if j%2==0: o.append(hi); hi-=1
        else: o.append(lo); lo+=1
    return o
def F(L,r):
    p=rho(L); return [[(L*(i-1) if j%2==1 else L*(r-i))+p[j-1] for j in range(1,L+1)] for i in range(1,r+1)]
# birth order: leg added at step r is the centre leg ceil(r/2); track identity by colour
def ids(r):
    o=[0]
    for s in range(2,r+1): o.insert((s+1)//2-1,s-1)
    return o
out=[]; y=0; W=X0*2+U*L*R
for r in range(1,R+1):
    f=F(L,r); m=L*r; h=m*U/4+30; y+=h; idl=ids(r)
    out.append('<text x="6" y="%d" font-size="13" fill="#555">%d leg%s</text>'%(y-h+16,r,'' if r==1 else 's'))
    out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="#888"/>'%(X0,y,X0+m*U,y))
    new=set(f[(r+1)//2-1]) if r>1 else set()
    if new:
        a,b=min(new),max(new)
        out.append('<rect x="%d" y="%d" width="%d" height="26" rx="5" fill="%s" opacity="0.18"/>'%(X0+a*U-14,y-6,(b-a)*U+28,col[idl[(r+1)//2-1]]))
    for k,l in enumerate(f):
        c=col[idl[k]]; prev=0
        for v in l:
            a,b=sorted((prev,v)); rx=(b-a)*U/2
            out.append('<path d="M %d %d A %g %g 0 0 1 %d %d" fill="none" stroke="%s" stroke-width="2"/>'%(X0+a*U,y,rx,rx/2,X0+b*U,y,c)); prev=v
    lab={0:'#222'}
    for k,l in enumerate(f):
        for v in l: lab[v]=col[idl[k]]
    for v in range(m+1):
        out.append('<circle cx="%d" cy="%d" r="4" fill="%s"/><text x="%d" y="%d" font-size="12" text-anchor="middle" fill="%s">%d</text>'%(X0+v*U,y,lab[v],X0+v*U,y+17,lab[v],v))
    y+=26
open('notes/img/equal_legs_build.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="sans-serif"><rect width="100%%" height="100%%" fill="white"/>%s</svg>'%(W,y+6,''.join(out)))
