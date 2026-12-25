"""Section 3 of INNER3.md in the limit with y_R of L0 counted right: y_R = R - x_R - t (not R - t). t = 1, R = 2. a, b = O-, R-nodes before v; O(r) = O-nodes from v on until r R-nodes are collected, 0 <= r <= 2 - b.
room = least slack of the best layout. SIDES=1: the last cut may also have Y begin on O (L0, L1, L2, L4). short_y.py SECONDS [old] ; old = the condition as printed in the text."""
import sys,random,time
S=.26; OLD='old' in sys.argv
def mk(cut,sl):
    P=[(0,0)]
    for c,s in zip(cut,sl): P.append((c,P[-1][1]+(c-P[-1][0])*s))
    def O(r):
        for (x0,y0),(x1,y1) in zip(P,P[1:]):
            if r<=x1: return y0+(y1-y0)*(r-x0)/(x1-x0) if x1>x0 else y1
        return P[-1][1]
    return O
def room(a,b,O,N,only=None,sides=True):
    h=1-b; T=O(2-b); H=O(h); c=[]
    def last(xr,xo,r): # X, B, M's below Y: Y starts on R above xo, or on O above xr ; Y = path from r on
        v=2-b-r-xo
        return max(v,T-O(r)-xr) if sides else v
    if not only or 'L1' in only: c.append((min(a-S*(h+H),h-a,last(b,a,h)),'L1')); 
    if (not only or 'L1' in only): c.append((min(b-S*(h+H),H-b,last(b,a,h)),'L1r'))
    if not only or 'L0' in only:
        mu=S*(1+O(1)); c.append(((1-a-mu) if OLD else last(b+mu,a+mu,1),'L0'))
    for m in range(1,N):
        r=m/N*(1-b*0); 
        o=O(r)
        if (not only or 'L2' in only) and r+h<=2-b:
            M3=S*(h+O(r+h)-o); Y=last(b+r,a+o,r+h)
            c.append((min(Y,a+o-M3,h-M3,h-a-S*(r+o)),'L2'))
        if (not only or 'L4' in only) and r<h: c.append((min(a-S*(r+o),r-a,r-S*(h-r+H-o),H-o-r,last(b+r,a+o,h)),'L4'))
    return max(c)
def rnd(g):
    n=g.randint(1,5); b=g.random()*.67; a=min(1-b,b*g.uniform(.5,2)); cut=sorted(g.random()*(2-b) for _ in range(n-1))+[2-b]; return [a,b,cut,[g.choice((.5,1,2,g.uniform(.5,2))) for _ in range(n)]]
def mut(p,g):
    a,b,cut,sl=p[0],p[1],p[2][:],p[3][:]; e=10**-g.uniform(.5,3)*g.choice((1,-1)); k=g.random()
    if k<.25: b=min(.667,max(.0,b+e))
    elif k<.5: a+=e
    elif k<.75 and len(cut)>1: i=g.randrange(len(cut)-1); cut[i]+=e
    else: i=g.randrange(len(sl)); sl[i]=min(2,max(.5,sl[i]+3*e)) if g.random()<.6 else g.choice((.5,1,2))
    a=min(a,2*b,1-b); a=max(a,b/2); cut[-1]=2-b; cut=sorted(min(max(c,0),2-b) for c in cut); return [a,b,cut,sl]
def climb(seed,secs,XM,only,sides):
    g=random.Random(seed); t0=time.time(); out=[]
    while time.time()-t0<secs:
        p=rnd(g)
        if p[0]+p[1]>XM: continue
        v=room(p[0],p[1],mk(p[2],p[3]),40,only,sides)[0]; s=0
        while s<150 and time.time()-t0<secs:
            q=mut(p,g)
            if q[0]+q[1]>XM: continue
            w=room(q[0],q[1],mk(q[2],q[3]),40,only,sides)[0]
            if w<v: p,v,s=q,w,0
            else: s+=1
        out.append((room(p[0],p[1],mk(p[2],p[3]),1200,only,sides),[round(x,3) for x in p[:2]],[round(x,3) for x in p[2]],[round(x,2) for x in p[3]]))
    out.sort(key=lambda z:z[0][0]); return out
if __name__=="__main__":
    from multiprocessing import Pool
    secs=float(sys.argv[1])
    for sides in (False,True):
        with Pool(4) as P: R=sum(P.starmap(climb,[(s,secs,.93,None,sides) for s in range(4)]),[])
        R.sort(key=lambda z:z[0][0]); print("Y may begin on O:" ,sides,"climbs",len(R)); [print("  ",z) for z in R[:4]]
